"""HTTP transport: shared request/retry/error logic with a blocking and an asyncio front end (httpx)."""

from __future__ import annotations

import asyncio
import json
import os
import platform
import random
import time
from email.utils import parsedate_to_datetime
from typing import Any, Dict, Optional, Tuple, TypedDict

import httpx

from ._version import __version__
from .errors import (
    APIConnectionError,
    APITimeoutError,
    OctowayError,
    RateLimitError,
    make_api_error,
    read_error_body,
)

DEFAULT_BASE_URL = "https://api.octoway.ai"


class RequestOptions(TypedDict, total=False):
    """Per-call overrides."""

    timeout: float
    max_retries: int
    headers: Dict[str, str]


class _Config:
    def __init__(
        self,
        api_key: Optional[str],
        base_url: Optional[str],
        timeout: float,
        max_retries: int,
        default_headers: Optional[Dict[str, str]],
    ) -> None:
        self.api_key = api_key or os.environ.get("OCTOWAY_API_KEY")
        base = base_url or os.environ.get("OCTOWAY_BASE_URL") or DEFAULT_BASE_URL
        base = base.rstrip("/")
        self.base_url = base[:-3] if base.endswith("/v1") else base
        self.timeout = timeout
        self.max_retries = max_retries
        self.default_headers = dict(default_headers or {})

    def headers(self, *, no_auth: bool, has_json: bool, extra: Optional[Dict[str, str]]) -> Dict[str, str]:
        h = {
            "Accept": "application/json",
            "User-Agent": f"octoway-python/{__version__} python/{platform.python_version()}",
            **self.default_headers,
            **(extra or {}),
        }
        if not no_auth:
            if not self.api_key:
                raise OctowayError(
                    "Missing API key. Pass `api_key` to the client or set the OCTOWAY_API_KEY environment variable."
                )
            h["Authorization"] = f"Bearer {self.api_key}"
        if has_json:
            h["Content-Type"] = "application/json"
        return h


def parse_body(text: str) -> Any:
    if not text:
        return None
    try:
        return json.loads(text)
    except ValueError:
        return text


def check_envelope(body: Any, request_id: Optional[str]) -> None:
    """``/api/octoway/*`` business failure: HTTP 200 + ``{"code": not 200, "msg": ...}``."""
    if (
        isinstance(body, dict)
        and isinstance(body.get("code"), int)
        and not isinstance(body.get("code"), bool)
        and body["code"] != 200
        and isinstance(body.get("msg"), str)
    ):
        raise make_api_error(body["code"], body["msg"], body=body, request_id=request_id)


def error_from_response(resp: httpx.Response, text: str) -> Tuple[Any, Any]:
    body = parse_body(text)
    info = read_error_body(body)
    err = make_api_error(
        resp.status_code,
        info.get("message") or f"HTTP {resp.status_code}",
        code=info.get("code"),
        type=info.get("type"),
        body=body,
        request_id=resp.headers.get("x-request-id"),
    )
    if isinstance(err, RateLimitError):
        err.retry_after = retry_after_seconds(resp)
    return err, info.get("code")


def retry_after_seconds(resp: httpx.Response) -> Optional[float]:
    h = resp.headers.get("retry-after")
    if not h:
        return None
    try:
        return float(h)
    except ValueError:
        try:
            return max(0.0, parsedate_to_datetime(h).timestamp() - time.time())
        except (TypeError, ValueError):
            return None


def backoff(attempt: int) -> float:
    return float(min(0.5 * 2**attempt, 8.0) * (0.75 + random.random() * 0.5))


def retry_delay(resp: httpx.Response, attempt: int) -> float:
    ra = retry_after_seconds(resp)
    return ra if ra is not None and ra <= 60 else backoff(attempt)


def is_retryable(method: str, status: int, code: Optional[str]) -> bool:
    """A submitting POST may already have created a task / charged credits: only 429 (rejected before processing)
    is retried for it. GETs also retry 408 and 5xx (except a deliberately offline model)."""
    if status == 429:
        return True
    if method == "GET":
        return status == 408 or (status >= 500 and code != "model_temporarily_offline")
    return False


class SyncHttp:
    """Blocking transport."""

    def __init__(self, cfg: _Config, client: Optional[httpx.Client] = None) -> None:
        self.cfg = cfg
        self._client = client or httpx.Client()
        self._owns = client is None

    def close(self) -> None:
        if self._owns:
            self._client.close()

    def request(
        self,
        method: str,
        path: str,
        *,
        json: Any = None,
        data: Optional[Dict[str, Any]] = None,
        files: Any = None,
        params: Optional[Dict[str, Any]] = None,
        no_auth: bool = False,
        stream: bool = False,
        options: Optional[RequestOptions] = None,
        accept: Optional[str] = None,
    ) -> Any:
        opts = options or {}
        timeout = opts.get("timeout", self.cfg.timeout)
        max_retries = opts.get("max_retries", self.cfg.max_retries)
        extra = dict(opts.get("headers") or {})
        if accept:
            extra.setdefault("Accept", accept)
        headers = self.cfg.headers(no_auth=no_auth, has_json=json is not None, extra=extra)
        url = self.cfg.base_url + path

        attempt = 0
        while True:
            try:
                req = self._client.build_request(
                    method, url, headers=headers, json=json, data=data, files=files, params=params, timeout=timeout
                )
                resp = self._client.send(req, stream=stream)
            except httpx.TimeoutException as e:
                if method == "GET" and attempt < max_retries:
                    time.sleep(backoff(attempt))
                    attempt += 1
                    continue
                raise APITimeoutError() from e
            except httpx.TransportError as e:
                if method == "GET" and attempt < max_retries:
                    time.sleep(backoff(attempt))
                    attempt += 1
                    continue
                raise APIConnectionError(f"Connection error: {e}") from e

            if resp.is_success:
                if stream:
                    return resp
                body = parse_body(resp.text)
                check_envelope(body, resp.headers.get("x-request-id"))
                return body

            if stream:
                resp.read()
            text = resp.text
            resp.close()
            err, code = error_from_response(resp, text)
            if is_retryable(method, resp.status_code, code) and attempt < max_retries:
                time.sleep(retry_delay(resp, attempt))
                attempt += 1
                continue
            raise err


class AsyncHttp:
    """asyncio transport."""

    def __init__(self, cfg: _Config, client: Optional[httpx.AsyncClient] = None) -> None:
        self.cfg = cfg
        self._client = client or httpx.AsyncClient()
        self._owns = client is None

    async def aclose(self) -> None:
        if self._owns:
            await self._client.aclose()

    async def request(
        self,
        method: str,
        path: str,
        *,
        json: Any = None,
        data: Optional[Dict[str, Any]] = None,
        files: Any = None,
        params: Optional[Dict[str, Any]] = None,
        no_auth: bool = False,
        stream: bool = False,
        options: Optional[RequestOptions] = None,
        accept: Optional[str] = None,
    ) -> Any:
        opts = options or {}
        timeout = opts.get("timeout", self.cfg.timeout)
        max_retries = opts.get("max_retries", self.cfg.max_retries)
        extra = dict(opts.get("headers") or {})
        if accept:
            extra.setdefault("Accept", accept)
        headers = self.cfg.headers(no_auth=no_auth, has_json=json is not None, extra=extra)
        url = self.cfg.base_url + path

        attempt = 0
        while True:
            try:
                req = self._client.build_request(
                    method, url, headers=headers, json=json, data=data, files=files, params=params, timeout=timeout
                )
                resp = await self._client.send(req, stream=stream)
            except httpx.TimeoutException as e:
                if method == "GET" and attempt < max_retries:
                    await asyncio.sleep(backoff(attempt))
                    attempt += 1
                    continue
                raise APITimeoutError() from e
            except httpx.TransportError as e:
                if method == "GET" and attempt < max_retries:
                    await asyncio.sleep(backoff(attempt))
                    attempt += 1
                    continue
                raise APIConnectionError(f"Connection error: {e}") from e

            if resp.is_success:
                if stream:
                    return resp
                body = parse_body(resp.text)
                check_envelope(body, resp.headers.get("x-request-id"))
                return body

            if stream:
                await resp.aread()
            text = resp.text
            await resp.aclose()
            err, code = error_from_response(resp, text)
            if is_retryable(method, resp.status_code, code) and attempt < max_retries:
                await asyncio.sleep(retry_delay(resp, attempt))
                attempt += 1
                continue
            raise err
