"""The Octoway clients: :class:`Octoway` (blocking) and :class:`AsyncOctoway` (asyncio)."""

from __future__ import annotations

from typing import Any, Dict, Optional

import httpx

from ._generated import AsyncCapabilityNamespaces, CapabilityNamespaces
from ._http import AsyncHttp, SyncHttp, _Config
from ._resources import (
    AsyncChat,
    AsyncMessages,
    AsyncModels,
    AsyncResponses,
    AsyncTasks,
    Chat,
    Messages,
    Models,
    Responses,
    Tasks,
)


class Octoway(CapabilityNamespaces):
    """Blocking client.

    >>> client = Octoway()  # reads OCTOWAY_API_KEY
    >>> r = client.chat.completions.create(model="claude-sonnet-5", messages=[{"role": "user", "content": "Hi"}])
    >>> video = client.video.kling.text_to_video.run(model="kling-2.6", prompt="A paper boat in the rain")

    Args:
        api_key: Defaults to the ``OCTOWAY_API_KEY`` environment variable.
        base_url: Defaults to ``https://api.octoway.ai`` (or ``OCTOWAY_BASE_URL``). A trailing ``/v1`` is ignored.
        timeout: Per-request timeout in seconds (default 600).
        max_retries: Max retries for retryable errors (default 2). Submitting POSTs are retried on 429 only.
        default_headers: Extra headers sent with every request.
        http_client: Your own ``httpx.Client`` (proxies, mTLS, test transports).
    """

    def __init__(
        self,
        *,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        timeout: float = 600.0,
        max_retries: int = 2,
        default_headers: Optional[Dict[str, str]] = None,
        http_client: Optional[httpx.Client] = None,
    ) -> None:
        self._http = SyncHttp(_Config(api_key, base_url, timeout, max_retries, default_headers), http_client)
        self.chat = Chat(self._http)
        self.messages = Messages(self._http)
        self.responses = Responses(self._http)
        self.models = Models(self._http)
        self.tasks = Tasks(self._http)
        self._init_namespaces(self._http)

    @property
    def base_url(self) -> str:
        return self._http.cfg.base_url

    def close(self) -> None:
        self._http.close()

    def __enter__(self) -> "Octoway":
        return self

    def __exit__(self, *exc: Any) -> None:
        self.close()


class AsyncOctoway(AsyncCapabilityNamespaces):
    """asyncio client. Same surface as :class:`Octoway`, every call is awaited.

    >>> async with AsyncOctoway() as client:
    ...     video = await client.video.kling.text_to_video.run(model="kling-2.6", prompt="A paper boat")
    """

    def __init__(
        self,
        *,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
        timeout: float = 600.0,
        max_retries: int = 2,
        default_headers: Optional[Dict[str, str]] = None,
        http_client: Optional[httpx.AsyncClient] = None,
    ) -> None:
        self._http = AsyncHttp(_Config(api_key, base_url, timeout, max_retries, default_headers), http_client)
        self.chat = AsyncChat(self._http)
        self.messages = AsyncMessages(self._http)
        self.responses = AsyncResponses(self._http)
        self.models = AsyncModels(self._http)
        self.tasks = AsyncTasks(self._http)
        self._init_namespaces(self._http)

    @property
    def base_url(self) -> str:
        return self._http.cfg.base_url

    async def aclose(self) -> None:
        await self._http.aclose()

    async def __aenter__(self) -> "AsyncOctoway":
        return self

    async def __aexit__(self, *exc: Any) -> None:
        await self.aclose()
