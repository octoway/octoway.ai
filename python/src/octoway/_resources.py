"""Hand-written resources: chat protocols, model catalog and the generic task API (blocking + asyncio)."""

from __future__ import annotations

from typing import Any, Dict, List, Literal, Optional, cast, overload
from urllib.parse import quote

from ._http import AsyncHttp, RequestOptions, SyncHttp
from ._sse import AsyncStream, Stream
from ._task import AsyncTask, Task, TaskResult, extract_task_id, normalize_result
from .errors import OctowayError
from .types import (
    ChatCompletion,
    ChatCompletionChunk,
    Message,
    MessageStreamEvent,
    ModelInfo,
    ModelList,
)

SSE = "text/event-stream"


def _body(model: str, extra: Dict[str, Any], **fixed: Any) -> Dict[str, Any]:
    body: Dict[str, Any] = {"model": model}
    body.update({k: v for k, v in fixed.items() if v is not None})
    body.update(extra)
    return body


# --------------------------------------------------------------------------- blocking


class Completions:
    def __init__(self, http: SyncHttp) -> None:
        self._http = http

    @overload
    def create(self, *, model: str, messages: List[Dict[str, Any]], stream: Literal[True],
               request_options: Optional[RequestOptions] = ..., **extra: Any) -> Stream[ChatCompletionChunk]: ...
    @overload
    def create(self, *, model: str, messages: List[Dict[str, Any]], stream: Literal[False] = ...,
               request_options: Optional[RequestOptions] = ..., **extra: Any) -> ChatCompletion: ...
    def create(self, *, model: str, messages: List[Dict[str, Any]], stream: bool = False,
               request_options: Optional[RequestOptions] = None, **extra: Any) -> Any:
        """``POST /v1/chat/completions`` (OpenAI protocol). With ``stream=True`` returns an iterable :class:`Stream`."""
        body = _body(model, extra, messages=messages, stream=True if stream else None)
        if stream:
            return Stream(self._http.request("POST", "/v1/chat/completions", json=body, stream=True,
                                             options=request_options, accept=SSE))
        return self._http.request("POST", "/v1/chat/completions", json=body, options=request_options)


class Chat:
    def __init__(self, http: SyncHttp) -> None:
        self.completions = Completions(http)


class Messages:
    """``POST /v1/messages`` (Anthropic protocol). Works with any chat model; non-Claude models are converted."""

    def __init__(self, http: SyncHttp) -> None:
        self._http = http

    @overload
    def create(self, *, model: str, max_tokens: int, messages: List[Dict[str, Any]], stream: Literal[True],
               request_options: Optional[RequestOptions] = ..., **extra: Any) -> Stream[MessageStreamEvent]: ...
    @overload
    def create(self, *, model: str, max_tokens: int, messages: List[Dict[str, Any]], stream: Literal[False] = ...,
               request_options: Optional[RequestOptions] = ..., **extra: Any) -> Message: ...
    def create(self, *, model: str, max_tokens: int, messages: List[Dict[str, Any]], stream: bool = False,
               request_options: Optional[RequestOptions] = None, **extra: Any) -> Any:
        body = _body(model, extra, max_tokens=max_tokens, messages=messages, stream=True if stream else None)
        if stream:
            return Stream(self._http.request("POST", "/v1/messages", json=body, stream=True,
                                             options=request_options, accept=SSE))
        return self._http.request("POST", "/v1/messages", json=body, options=request_options)


class Responses:
    """``POST /v1/responses`` (OpenAI Responses protocol)."""

    def __init__(self, http: SyncHttp) -> None:
        self._http = http

    def create(self, *, model: str, input: Any = None, stream: bool = False,
               request_options: Optional[RequestOptions] = None, **extra: Any) -> Any:
        body = _body(model, extra, input=input, stream=True if stream else None)
        if stream:
            return Stream(self._http.request("POST", "/v1/responses", json=body, stream=True,
                                             options=request_options, accept=SSE))
        return self._http.request("POST", "/v1/responses", json=body, options=request_options)


class Models:
    """Model catalog (public, no API key needed)."""

    def __init__(self, http: SyncHttp) -> None:
        self._http = http

    def list(self, *, request_options: Optional[RequestOptions] = None) -> ModelList:
        return cast(ModelList, self._http.request("GET", "/v1/models", no_auth=True, options=request_options))

    def retrieve(self, id: str, *, request_options: Optional[RequestOptions] = None) -> ModelInfo:
        """The id may contain a slash (for example ``anthropic/claude-x``)."""
        path = "/".join(quote(p, safe="") for p in id.split("/"))
        return cast(ModelInfo, self._http.request("GET", f"/v1/models/{path}", no_auth=True, options=request_options))


class Tasks:
    """Generic async task API (``/api/octoway/generator/{model}`` + ``/api/octoway/info/{model}``).

    Prefer the typed methods such as ``client.video.kling.image_to_video``; this is the fallback for new models
    that have no generated method yet.
    """

    def __init__(self, http: SyncHttp) -> None:
        self._http = http

    def submit(self, model: str, body: Dict[str, Any], *, request_options: Optional[RequestOptions] = None) -> Task:
        res = self._http.request("POST", f"/api/octoway/generator/{quote(model, safe='')}", json=body,
                                 options=request_options)
        tid = extract_task_id(res)
        if not tid:
            raise OctowayError("The response did not contain a task id.")
        return Task(tid, lambda i: self.get(model, i), res)

    def get(self, model: str, id: str) -> TaskResult:
        res = self._http.request("GET", f"/api/octoway/info/{quote(model, safe='')}", params={"id": id})
        return normalize_result(id, res)

    def task(self, model: str, id: str) -> Task:
        return Task(id, lambda i: self.get(model, i))


# --------------------------------------------------------------------------- asyncio


class AsyncCompletions:
    def __init__(self, http: AsyncHttp) -> None:
        self._http = http

    @overload
    async def create(self, *, model: str, messages: List[Dict[str, Any]], stream: Literal[True],
                     request_options: Optional[RequestOptions] = ..., **extra: Any) -> AsyncStream[ChatCompletionChunk]: ...
    @overload
    async def create(self, *, model: str, messages: List[Dict[str, Any]], stream: Literal[False] = ...,
                     request_options: Optional[RequestOptions] = ..., **extra: Any) -> ChatCompletion: ...
    async def create(self, *, model: str, messages: List[Dict[str, Any]], stream: bool = False,
                     request_options: Optional[RequestOptions] = None, **extra: Any) -> Any:
        body = _body(model, extra, messages=messages, stream=True if stream else None)
        if stream:
            return AsyncStream(await self._http.request("POST", "/v1/chat/completions", json=body, stream=True,
                                                        options=request_options, accept=SSE))
        return await self._http.request("POST", "/v1/chat/completions", json=body, options=request_options)


class AsyncChat:
    def __init__(self, http: AsyncHttp) -> None:
        self.completions = AsyncCompletions(http)


class AsyncMessages:
    def __init__(self, http: AsyncHttp) -> None:
        self._http = http

    @overload
    async def create(self, *, model: str, max_tokens: int, messages: List[Dict[str, Any]], stream: Literal[True],
                     request_options: Optional[RequestOptions] = ..., **extra: Any) -> AsyncStream[MessageStreamEvent]: ...
    @overload
    async def create(self, *, model: str, max_tokens: int, messages: List[Dict[str, Any]], stream: Literal[False] = ...,
                     request_options: Optional[RequestOptions] = ..., **extra: Any) -> Message: ...
    async def create(self, *, model: str, max_tokens: int, messages: List[Dict[str, Any]], stream: bool = False,
                     request_options: Optional[RequestOptions] = None, **extra: Any) -> Any:
        body = _body(model, extra, max_tokens=max_tokens, messages=messages, stream=True if stream else None)
        if stream:
            return AsyncStream(await self._http.request("POST", "/v1/messages", json=body, stream=True,
                                                        options=request_options, accept=SSE))
        return await self._http.request("POST", "/v1/messages", json=body, options=request_options)


class AsyncResponses:
    def __init__(self, http: AsyncHttp) -> None:
        self._http = http

    async def create(self, *, model: str, input: Any = None, stream: bool = False,
                     request_options: Optional[RequestOptions] = None, **extra: Any) -> Any:
        body = _body(model, extra, input=input, stream=True if stream else None)
        if stream:
            return AsyncStream(await self._http.request("POST", "/v1/responses", json=body, stream=True,
                                                        options=request_options, accept=SSE))
        return await self._http.request("POST", "/v1/responses", json=body, options=request_options)


class AsyncModels:
    def __init__(self, http: AsyncHttp) -> None:
        self._http = http

    async def list(self, *, request_options: Optional[RequestOptions] = None) -> ModelList:
        return cast(ModelList, await self._http.request("GET", "/v1/models", no_auth=True, options=request_options))

    async def retrieve(self, id: str, *, request_options: Optional[RequestOptions] = None) -> ModelInfo:
        path = "/".join(quote(p, safe="") for p in id.split("/"))
        return cast(ModelInfo, await self._http.request("GET", f"/v1/models/{path}", no_auth=True, options=request_options))


class AsyncTasks:
    def __init__(self, http: AsyncHttp) -> None:
        self._http = http

    async def submit(self, model: str, body: Dict[str, Any], *,
                     request_options: Optional[RequestOptions] = None) -> AsyncTask:
        res = await self._http.request("POST", f"/api/octoway/generator/{quote(model, safe='')}", json=body,
                                       options=request_options)
        tid = extract_task_id(res)
        if not tid:
            raise OctowayError("The response did not contain a task id.")
        return AsyncTask(tid, lambda i: self.get(model, i), res)

    async def get(self, model: str, id: str) -> TaskResult:
        res = await self._http.request("GET", f"/api/octoway/info/{quote(model, safe='')}", params={"id": id})
        return normalize_result(id, res)

    def task(self, model: str, id: str) -> AsyncTask:
        return AsyncTask(id, lambda i: self.get(model, i))
