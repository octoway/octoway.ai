"""Server-Sent Events parsing and the Stream / AsyncStream wrappers."""

from __future__ import annotations

import json
import re
from typing import Any, AsyncIterator, Dict, Generic, Iterator, List, Optional, TypeVar

import httpx

from .errors import OctowayError, make_api_error, read_error_body

T = TypeVar("T")

_EOL = re.compile(r"\r\n|\n|\r")


class SSEParser:
    """Incremental SSE parser. Feed text chunks in; get complete events out.

    Handles ``\\n`` / ``\\r\\n`` / ``\\r``, events split across chunks, multi-line ``data`` (joined with ``\\n``)
    and comment / keep-alive lines.
    """

    def __init__(self) -> None:
        self._buf = ""
        self._event: Optional[str] = None
        self._data: List[str] = []

    def _flush(self) -> Optional[Dict[str, Any]]:
        if not self._data:
            self._event = None
            return None
        ev = {"event": self._event, "data": "\n".join(self._data)}
        self._event, self._data = None, []
        return ev

    def feed(self, text: str) -> List[Dict[str, Any]]:
        self._buf += text
        out: List[Dict[str, Any]] = []
        while True:
            m = _EOL.search(self._buf)
            if not m:
                break
            # a lone "\r" at the very end may be the first half of "\r\n": wait for more input
            if m.group() == "\r" and m.end() == len(self._buf):
                break
            line, self._buf = self._buf[: m.start()], self._buf[m.end():]
            if line == "":
                ev = self._flush()
                if ev:
                    out.append(ev)
            elif line.startswith(":"):
                continue
            else:
                field, _, val = line.partition(":")
                if val.startswith(" "):
                    val = val[1:]
                if field == "event":
                    self._event = val
                elif field == "data":
                    self._data.append(val)
        return out

    def finish(self) -> List[Dict[str, Any]]:
        out: List[Dict[str, Any]] = []
        tail = self._buf
        self._buf = ""
        if tail.startswith("data:"):
            self._data.append(tail[5:].lstrip(" "))
        ev = self._flush()
        if ev:
            out.append(ev)
        return out


def decode_event(ev: Dict[str, Any], status: int) -> Any:
    """Return the parsed JSON of an event, ``_DONE`` for ``[DONE]``; raise on a stream error."""
    data = ev["data"]
    if data == "[DONE]":
        return _DONE
    try:
        obj = json.loads(data)
    except ValueError as e:
        raise OctowayError(f"Could not parse stream event: {data[:200]}") from e
    # errors inside the stream: OpenAI sends data:{error:{...}}, Anthropic sends `event: error`
    if ev.get("event") == "error" or (isinstance(obj, dict) and obj.get("error") and not obj.get("choices")):
        info = read_error_body(obj)
        raise make_api_error(status, info.get("message") or "Stream error", code=info.get("code"),
                             type=info.get("type"), body=obj)
    return obj


_DONE = object()


class Stream(Generic[T]):
    """A streaming response: ``for chunk in stream``. Leaving the loop early (or ``close()``) cancels the request."""

    def __init__(self, response: httpx.Response) -> None:
        self._response = response
        self._consumed = False

    def __iter__(self) -> Iterator[T]:
        if self._consumed:
            raise OctowayError("Cannot iterate a Stream twice; create a new request.")
        self._consumed = True
        parser = SSEParser()
        try:
            for text in self._response.iter_text():
                for ev in parser.feed(text):
                    obj = decode_event(ev, self._response.status_code)
                    if obj is _DONE:
                        return
                    yield obj
            for ev in parser.finish():
                obj = decode_event(ev, self._response.status_code)
                if obj is _DONE:
                    return
                yield obj
        finally:
            self._response.close()

    def close(self) -> None:
        self._response.close()

    def __enter__(self) -> "Stream[T]":
        return self

    def __exit__(self, *exc: Any) -> None:
        self.close()


class AsyncStream(Generic[T]):
    """Like :class:`Stream` for the asyncio client: ``async for chunk in stream``."""

    def __init__(self, response: httpx.Response) -> None:
        self._response = response
        self._consumed = False

    async def __aiter__(self) -> AsyncIterator[T]:
        if self._consumed:
            raise OctowayError("Cannot iterate a Stream twice; create a new request.")
        self._consumed = True
        parser = SSEParser()
        try:
            async for text in self._response.aiter_text():
                for ev in parser.feed(text):
                    obj = decode_event(ev, self._response.status_code)
                    if obj is _DONE:
                        return
                    yield obj
            for ev in parser.finish():
                obj = decode_event(ev, self._response.status_code)
                if obj is _DONE:
                    return
                yield obj
        finally:
            await self._response.aclose()

    async def close(self) -> None:
        await self._response.aclose()

    async def __aenter__(self) -> "AsyncStream[T]":
        return self

    async def __aexit__(self, *exc: Any) -> None:
        await self.close()
