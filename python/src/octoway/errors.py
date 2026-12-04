"""Exceptions raised by the Octoway SDK. Everything derives from :class:`OctowayError`."""

from __future__ import annotations

from typing import Any, Dict, Optional


class OctowayError(Exception):
    """Base class of every error raised by this SDK."""


class APIConnectionError(OctowayError):
    """Network-level failure (DNS, connection reset, ...). The request may or may not have reached the server."""


class APITimeoutError(APIConnectionError):
    """The request exceeded the configured timeout."""

    def __init__(self, message: str = "Request timed out.") -> None:
        super().__init__(message)


class APIError(OctowayError):
    """The server answered with an error: a non-2xx HTTP status, or a ``{code,msg}`` envelope whose code is not 200."""

    def __init__(
        self,
        message: str,
        *,
        status: int,
        code: Optional[str] = None,
        type: Optional[str] = None,
        body: Any = None,
        request_id: Optional[str] = None,
    ) -> None:
        super().__init__(message)
        self.message = message
        self.status = status
        #: Machine-readable code such as ``invalid_api_key``, ``insufficient_quota``, ``model_temporarily_offline``.
        self.code = code
        self.type = type
        self.body = body
        self.request_id = request_id


class BadRequestError(APIError):
    """400."""


class AuthenticationError(APIError):
    """401: the API key is missing or invalid."""


class InsufficientCreditsError(APIError):
    """402: not enough credits."""


class PermissionDeniedError(APIError):
    """403: this key is not allowed to use the model."""


class NotFoundError(APIError):
    """404: the model does not exist or has been permanently retired (``model_not_found``)."""


class RateLimitError(APIError):
    """429. ``retry_after`` is the number of seconds the server asked you to wait, if it said."""

    retry_after: Optional[float] = None


class ModelOfflineError(APIError):
    """503 ``model_temporarily_offline``: nothing is charged and no task is created; retry later."""


class InternalServerError(APIError):
    """5xx."""


class TaskFailedError(OctowayError):
    """The task was created but ended in failure (failed tasks are refunded automatically)."""

    def __init__(self, task_id: str, message: str, raw: Any = None) -> None:
        super().__init__(message)
        self.task_id = task_id
        self.raw = raw


class TaskTimeoutError(OctowayError):
    """``wait()`` gave up before the task finished. The task keeps running and can still be queried."""

    def __init__(self, task_id: str, seconds: float) -> None:
        super().__init__(f"Task {task_id} did not finish within {seconds:g} s.")
        self.task_id = task_id


def make_api_error(
    status: int,
    message: str,
    *,
    code: Optional[str] = None,
    type: Optional[str] = None,
    body: Any = None,
    request_id: Optional[str] = None,
) -> APIError:
    """Map a response to the matching error class. ``status`` is the HTTP status or the envelope code."""
    kwargs: Dict[str, Any] = dict(status=status, code=code, type=type, body=body, request_id=request_id)
    if status == 400:
        return BadRequestError(message, **kwargs)
    if status == 401:
        return AuthenticationError(message, **kwargs)
    if status == 402:
        return InsufficientCreditsError(message, **kwargs)
    if status == 403:
        return PermissionDeniedError(message, **kwargs)
    if status == 404:
        return NotFoundError(message, **kwargs)
    if status == 429:
        return RateLimitError(message, **kwargs)
    if status == 503 and code == "model_temporarily_offline":
        return ModelOfflineError(message, **kwargs)
    if status >= 500:
        return InternalServerError(message, **kwargs)
    return APIError(message, **kwargs)


def read_error_body(body: Any) -> Dict[str, Optional[str]]:
    """Read error details from a response body.

    Shapes: ``/v1/*`` -> ``{"error": {"message", "type", "code"}}``; ``/api/octoway/*`` -> ``{"code", "msg", "data"}``
    (a business failure can arrive with HTTP 200); RFC 7807-style problem bodies such as Cloudflare's use ``title``/``detail``.
    """
    if not isinstance(body, dict):
        return {}
    err = body.get("error")
    if isinstance(err, dict):
        return {"message": err.get("message"), "code": _s(err.get("code")), "type": err.get("type")}
    if isinstance(err, str):
        return {"message": err}
    for key in ("msg", "message"):
        if isinstance(body.get(key), str):
            return {"message": body[key]}
    if isinstance(body.get("title"), str):
        detail = body.get("detail")
        return {"message": f"{body['title']}: {detail}" if isinstance(detail, str) else body["title"]}
    return {}


def _s(v: Any) -> Optional[str]:
    return None if v is None else str(v)
