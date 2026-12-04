"""Task results, status normalization and the Task / AsyncTask handles."""

from __future__ import annotations

import asyncio
import json
import re
import time
from dataclasses import dataclass, field
from typing import Any, Awaitable, Callable, Dict, List, Optional

from .errors import TaskFailedError, TaskTimeoutError

SUCCESS = {"succeeded", "success", "successful", "completed", "complete", "done", "finished"}
FAILED = {"failed", "fail", "failure", "error", "errored", "cancelled", "canceled"}
PENDING = {"pending", "queued", "queueing", "submitted", "waiting", "created"}


@dataclass
class TaskResult:
    """Normalized state of a task.

    ``status`` is one of ``pending`` / ``running`` / ``succeeded`` / ``failed``. Channels use different raw words
    (``succeeded`` / ``success``, ``queued`` / ``PROCESSING`` ...); they are mapped for you.
    """

    id: str
    status: str
    #: First result URL once succeeded (image / video / audio / report ...).
    result_url: Optional[str] = None
    #: All result URLs (several images, several songs, ...).
    result_urls: List[str] = field(default_factory=list)
    #: Whatever the channel reports (usually 0-100, a few use 0-1). Use ``status``, not this, to decide if it is done.
    progress: Optional[float] = None
    #: ``{"code": ..., "message": ...}`` when failed.
    error: Optional[Dict[str, Any]] = None
    #: The raw server response. Channel-specific fields (Suno clips, FFmpeg probe data, ...) live here.
    raw: Any = None


def normalize_status(raw: Any) -> str:
    s = str(raw if raw is not None else "").strip().lower()
    if s in SUCCESS:
        return "succeeded"
    if s in FAILED:
        return "failed"
    if s in PENDING:
        return "pending"
    return "running"


def parse_result_urls(v: Any) -> List[str]:
    """``resultUrl`` may be a single URL, a comma-separated list, or a JSON array string."""
    if v is None or v == "":
        return []
    if isinstance(v, (list, tuple)):
        return [u for item in v for u in parse_result_urls(item)]
    s = str(v).strip()
    if s.startswith("["):
        try:
            return parse_result_urls(json.loads(s))
        except ValueError:
            pass
    # split only where a comma is followed by http(s):// so query strings containing commas survive
    return [p.strip() for p in re.split(r",(?=https?://)", s) if p.strip()]


def extract_task_id(body: Any) -> Optional[str]:
    """Task id from a submit response: envelope ``{"data": "<id>"}`` / ``{"data": {id|taskId}}`` or top-level ids."""
    if body is None:
        return None
    if isinstance(body, str):
        return body
    if not isinstance(body, dict):
        return None
    d = body.get("data")
    if isinstance(d, str) and d:
        return d
    if isinstance(d, dict):
        for k in ("id", "taskId", "task_id"):
            if d.get(k):
                return str(d[k])
    for k in ("task_id", "taskId", "id"):
        if body.get(k):
            return str(body[k])
    return None


def normalize_result(task_id: str, body: Any) -> TaskResult:
    """Turn any channel's query response into a :class:`TaskResult`."""
    t = body["data"] if isinstance(body, dict) and isinstance(body.get("data"), dict) else (body or {})
    if not isinstance(t, dict):
        t = {}
    status = normalize_status(t.get("status"))
    urls = parse_result_urls(_first(t, "resultUrl", "video_url", "result_url", "url"))
    # the envelope's own msg is "success" even when the task failed, so it is no use as a failure reason
    env_msg = body.get("msg") if isinstance(body, dict) else None
    env_msg = env_msg if isinstance(env_msg, str) and env_msg.lower() != "success" else None
    err = t.get("error")
    fail_msg = _first(t, "errorMsg", "error_msg") or (err.get("message") if isinstance(err, dict) else None) \
        or (err if isinstance(err, str) else None) or env_msg
    progress = t.get("progress")
    return TaskResult(
        id=task_id,
        status=status,
        result_url=urls[0] if urls else None,
        result_urls=urls,
        progress=progress if isinstance(progress, (int, float)) and not isinstance(progress, bool) else None,
        error=(
            {"code": str(err["code"]) if isinstance(err, dict) and err.get("code") else None,
             "message": str(fail_msg or "Task failed")}
            if status == "failed"
            else None
        ),
        raw=body,
    )


def _first(d: Dict[str, Any], *keys: str) -> Any:
    for k in keys:
        if d.get(k) not in (None, ""):
            return d[k]
    return None


OnUpdate = Callable[[TaskResult], None]


class Task:
    """A submitted task (blocking client)."""

    def __init__(self, id: str, fetch_once: Callable[[str], TaskResult], submitted: Any = None) -> None:
        self.id = id
        #: The raw submit response.
        self.submitted = submitted
        self._fetch_once = fetch_once

    def get(self) -> TaskResult:
        """Query the current state once."""
        return self._fetch_once(self.id)

    def wait(
        self,
        *,
        poll_interval: float = 3.0,
        max_poll_interval: float = 15.0,
        timeout: float = 1800.0,
        on_update: Optional[OnUpdate] = None,
    ) -> TaskResult:
        """Poll until the task ends.

        Returns the :class:`TaskResult` on success, raises :class:`TaskFailedError` if the task failed (it is refunded
        automatically) and :class:`TaskTimeoutError` once ``timeout`` seconds elapse. A timeout does not cancel the task.
        """
        deadline = time.monotonic() + timeout
        interval = poll_interval
        while True:
            r = self.get()
            if on_update:
                on_update(r)
            if r.status == "succeeded":
                return r
            if r.status == "failed":
                raise TaskFailedError(self.id, (r.error or {}).get("message", "Task failed"), r.raw)
            left = deadline - time.monotonic()
            if left <= 0:
                raise TaskTimeoutError(self.id, timeout)
            time.sleep(min(interval, left))
            interval = min(interval * 1.3, max_poll_interval)


class AsyncTask:
    """A submitted task (asyncio client)."""

    def __init__(self, id: str, fetch_once: Callable[[str], Awaitable[TaskResult]], submitted: Any = None) -> None:
        self.id = id
        self.submitted = submitted
        self._fetch_once = fetch_once

    async def get(self) -> TaskResult:
        return await self._fetch_once(self.id)

    async def wait(
        self,
        *,
        poll_interval: float = 3.0,
        max_poll_interval: float = 15.0,
        timeout: float = 1800.0,
        on_update: Optional[OnUpdate] = None,
    ) -> TaskResult:
        """Like :meth:`Task.wait`. Cancel the awaiting task to stop polling."""
        deadline = time.monotonic() + timeout
        interval = poll_interval
        while True:
            r = await self.get()
            if on_update:
                on_update(r)
            if r.status == "succeeded":
                return r
            if r.status == "failed":
                raise TaskFailedError(self.id, (r.error or {}).get("message", "Task failed"), r.raw)
            left = deadline - time.monotonic()
            if left <= 0:
                raise TaskTimeoutError(self.id, timeout)
            await asyncio.sleep(min(interval, left))
            interval = min(interval * 1.3, max_poll_interval)
