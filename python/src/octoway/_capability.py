"""Base classes behind the generated ``client.<category>.<model>.<capability>`` methods."""

from __future__ import annotations

import json
import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import IO, Any, ClassVar, Dict, List, Optional, Tuple, Union
from urllib.parse import quote

from ._http import AsyncHttp, RequestOptions, SyncHttp
from ._task import AsyncTask, Task, TaskResult, extract_task_id, normalize_result
from .errors import OctowayError

#: A file to upload: bytes, a path, an open binary file, or ``(filename, bytes | path | file)``.
Uploadable = Union[bytes, bytearray, str, "os.PathLike[str]", IO[bytes], Tuple[str, Any]]


@dataclass(frozen=True)
class Descriptor:
    """Generated from the spec: a static description of how to call one capability."""

    id: str
    mode: str  # "async" (submit + poll), "raw-async" (same, OpenAI-style video task) or "sync"
    method: str
    path: str  # may contain {var}, filled from the parameter of the same name
    query_path: Optional[str] = None  # "{id}" is the task id
    content_type: str = "application/json"
    task: Optional[str] = None  # `task` value that must always be sent in the body (Suno)
    path_vars: Tuple[str, ...] = ()
    form_names: Dict[str, str] = field(default_factory=dict)  # property -> form field name (image -> image[])
    file_fields: Tuple[str, ...] = ()


@dataclass
class Prepared:
    path: str
    json: Any = None
    data: Optional[Dict[str, Any]] = None
    files: Optional[List[Tuple[str, Tuple[str, bytes]]]] = None


def clean(body: Dict[str, Any], extra: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Drop ``None`` values (= not given) and merge undocumented extra fields."""
    out = {k: v for k, v in body.items() if v is not None}
    if extra:
        out.update(extra)
    return out


def unwrap_envelope(body: Any) -> Any:
    """Envelope ``{code, msg, data}`` -> ``data``; any other shape is returned unchanged."""
    if (
        isinstance(body, dict)
        and isinstance(body.get("code"), int)
        and isinstance(body.get("msg"), str)
        and "data" in body
    ):
        return body["data"]
    return body


def _read_file(value: Any, default_name: str) -> Tuple[str, bytes]:
    if isinstance(value, tuple) and len(value) == 2:
        name, content = value
        return str(name), _read_file(content, str(name))[1]
    if isinstance(value, (bytes, bytearray)):
        return default_name, bytes(value)
    if isinstance(value, (str, os.PathLike)):
        p = Path(value)
        return p.name, p.read_bytes()
    if hasattr(value, "read"):
        content = value.read()
        if isinstance(content, str):
            raise OctowayError("Open uploaded files in binary mode ('rb').")
        return Path(getattr(value, "name", default_name) or default_name).name, content
    raise OctowayError(f"Cannot upload a value of type {type(value).__name__}.")


def _form_value(v: Any) -> str:
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (dict, list)):
        return json.dumps(v, ensure_ascii=False)
    return str(v)


def prepare(d: Descriptor, params: Dict[str, Any]) -> Prepared:
    """Substitute path variables, inject the fixed ``task`` and build the JSON body or multipart form."""
    body = dict(params)
    if d.task and "task" not in body:
        body["task"] = d.task
    path = d.path
    for var in d.path_vars:
        val = body.pop(var, None)
        if val in (None, ""):
            raise OctowayError(f'{d.id}: missing required parameter "{var}" (used in the request path).')
        path = path.replace("{" + var + "}", quote(str(val), safe=""))

    if d.content_type != "multipart/form-data":
        return Prepared(path=path, json=body)

    files: List[Tuple[str, Tuple[str, bytes]]] = []
    data: Dict[str, Any] = {}
    for key, value in body.items():
        field_name = d.form_names.get(key, key)
        if key in d.file_fields:
            items = value if isinstance(value, list) else [value]
            for i, item in enumerate(items):
                files.append((field_name, _read_file(item, f"{key}{i}")))
        elif isinstance(value, list) and not any(isinstance(x, (dict, list)) for x in value):
            data[field_name] = [_form_value(x) for x in value]
        else:
            data[field_name] = _form_value(value)
    return Prepared(path=path, data=data, files=files or None)


def _call_kwargs(p: Prepared) -> Dict[str, Any]:
    return {"json": p.json, "data": p.data, "files": p.files}


class TaskCapability:
    """Task-based capability (blocking): submit to get a :class:`Task`, then poll."""

    D: ClassVar[Descriptor]

    def __init__(self, http: SyncHttp) -> None:
        self._http = http

    def _submit(self, body: Dict[str, Any], options: Optional[RequestOptions]) -> Task:
        p = prepare(self.D, body)
        res = self._http.request(self.D.method, p.path, options=options, **_call_kwargs(p))
        tid = extract_task_id(res)
        if not tid:
            raise OctowayError(f"{self.D.id}: the response did not contain a task id.")
        return Task(tid, self._query, res)

    def _run(self, body: Dict[str, Any], options: Optional[RequestOptions], **wait: Any) -> TaskResult:
        return self._submit(body, options).wait(**wait)

    def task(self, id: str) -> Task:
        """Rebuild a :class:`Task` from its id (for example to keep waiting in another process)."""
        return Task(id, self._query)

    def _query(self, id: str) -> TaskResult:
        if not self.D.query_path:
            raise OctowayError(f"{self.D.id}: this capability has no task query endpoint.")
        body = self._http.request("GET", self.D.query_path.replace("{id}", quote(id, safe="")))
        return normalize_result(id, body)


class DirectCapability:
    """Synchronous-API capability (blocking): one request returns the result (sync image generation, TTS, ...)."""

    D: ClassVar[Descriptor]

    def __init__(self, http: SyncHttp) -> None:
        self._http = http

    def _run(self, body: Dict[str, Any], options: Optional[RequestOptions]) -> Any:
        p = prepare(self.D, body)
        return unwrap_envelope(self._http.request(self.D.method, p.path, options=options, **_call_kwargs(p)))


class AsyncTaskCapability:
    """Task-based capability (asyncio)."""

    D: ClassVar[Descriptor]

    def __init__(self, http: AsyncHttp) -> None:
        self._http = http

    async def _submit(self, body: Dict[str, Any], options: Optional[RequestOptions]) -> AsyncTask:
        p = prepare(self.D, body)
        res = await self._http.request(self.D.method, p.path, options=options, **_call_kwargs(p))
        tid = extract_task_id(res)
        if not tid:
            raise OctowayError(f"{self.D.id}: the response did not contain a task id.")
        return AsyncTask(tid, self._query, res)

    async def _run(self, body: Dict[str, Any], options: Optional[RequestOptions], **wait: Any) -> TaskResult:
        return await (await self._submit(body, options)).wait(**wait)

    def task(self, id: str) -> AsyncTask:
        return AsyncTask(id, self._query)

    async def _query(self, id: str) -> TaskResult:
        if not self.D.query_path:
            raise OctowayError(f"{self.D.id}: this capability has no task query endpoint.")
        body = await self._http.request("GET", self.D.query_path.replace("{id}", quote(id, safe="")))
        return normalize_result(id, body)


class AsyncDirectCapability:
    """Synchronous-API capability (asyncio)."""

    D: ClassVar[Descriptor]

    def __init__(self, http: AsyncHttp) -> None:
        self._http = http

    async def _run(self, body: Dict[str, Any], options: Optional[RequestOptions]) -> Any:
        p = prepare(self.D, body)
        return unwrap_envelope(await self._http.request(self.D.method, p.path, options=options, **_call_kwargs(p)))
