from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Callable, Dict, List, Optional, Union

import httpx
import pytest

import octoway._http as http_mod
from octoway import AsyncOctoway, Octoway


@dataclass
class Call:
    url: str
    method: str
    headers: Dict[str, str]
    body: Any
    raw: bytes
    request: httpx.Request


Reply = Union[httpx.Response, Callable[[Call], httpx.Response]]


def jr(body: Any, status: int = 200, headers: Optional[Dict[str, str]] = None) -> httpx.Response:
    return httpx.Response(status, json=body, headers=headers)


class _Chunks(httpx.SyncByteStream, httpx.AsyncByteStream):
    """Delivers the given chunks one by one to either a sync or an async reader."""

    def __init__(self, chunks: List[str]) -> None:
        self._chunks = [c.encode() for c in chunks]

    def __iter__(self):
        yield from self._chunks

    async def __aiter__(self):
        for c in self._chunks:
            yield c


def sse(chunks: List[str], status: int = 200) -> httpx.Response:
    return httpx.Response(status, headers={"content-type": "text/event-stream"}, stream=_Chunks(chunks))


def err(status: int, code: str, type_: str = "invalid_request_error") -> httpx.Response:
    return jr({"error": {"message": f"msg {code}", "type": type_, "code": code}}, status)


class Mock:
    """Replays `replies` in order (the last one repeats) and records every call."""

    def __init__(self, replies: List[Reply]) -> None:
        self.replies = replies
        self.calls: List[Call] = []
        self._i = 0

    def handler(self, request: httpx.Request) -> httpx.Response:
        raw = request.read()
        body = None
        if raw and request.headers.get("content-type", "").startswith("application/json"):
            body = json.loads(raw)
        call = Call(str(request.url), request.method, dict(request.headers), body, raw, request)
        self.calls.append(call)
        r = self.replies[min(self._i, len(self.replies) - 1)]
        self._i += 1
        return r(call) if callable(r) else r


@pytest.fixture(autouse=True)
def no_sleep(monkeypatch):
    """Retries and polling must not really wait. Records the requested delays in `sleeps`."""
    sleeps: List[float] = []
    monkeypatch.setattr(http_mod.time, "sleep", lambda s: sleeps.append(s))
    import octoway._task as task_mod

    monkeypatch.setattr(task_mod.time, "sleep", lambda s: sleeps.append(s))
    return sleeps


def make(replies: List[Reply], **kw: Any):
    m = Mock(replies)
    c = Octoway(api_key="sk-test", http_client=httpx.Client(transport=httpx.MockTransport(m.handler)), **kw)
    return c, m


def make_async(replies: List[Reply], **kw: Any):
    m = Mock(replies)
    c = AsyncOctoway(api_key="sk-test", http_client=httpx.AsyncClient(transport=httpx.MockTransport(m.handler)), **kw)
    return c, m
