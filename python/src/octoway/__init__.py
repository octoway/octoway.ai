"""Official Python SDK for the Octoway API gateway.

>>> from octoway import Octoway
>>> client = Octoway()  # reads OCTOWAY_API_KEY
"""

from ._http import RequestOptions
from ._sse import AsyncStream, Stream
from ._task import AsyncTask, Task, TaskResult
from ._version import __version__
from .client import AsyncOctoway, Octoway
from .errors import (
    APIConnectionError,
    APIError,
    APITimeoutError,
    AuthenticationError,
    BadRequestError,
    InsufficientCreditsError,
    InternalServerError,
    ModelOfflineError,
    NotFoundError,
    OctowayError,
    PermissionDeniedError,
    RateLimitError,
    TaskFailedError,
    TaskTimeoutError,
)

__all__ = [
    "Octoway",
    "AsyncOctoway",
    "__version__",
    "RequestOptions",
    "Task",
    "AsyncTask",
    "TaskResult",
    "Stream",
    "AsyncStream",
    "OctowayError",
    "APIConnectionError",
    "APITimeoutError",
    "APIError",
    "BadRequestError",
    "AuthenticationError",
    "InsufficientCreditsError",
    "PermissionDeniedError",
    "NotFoundError",
    "RateLimitError",
    "ModelOfflineError",
    "InternalServerError",
    "TaskFailedError",
    "TaskTimeoutError",
]
