"""Loose response types for the chat protocols.

The chat types are deliberately permissive (``total=False``): the gateway passes fields through per protocol and they
vary by model. If you need the full OpenAI / Anthropic types, point their official SDKs at this gateway instead
(see the README).
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional, TypedDict


class Usage(TypedDict, total=False):
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int


class ChatMessage(TypedDict, total=False):
    role: str
    content: Any
    name: str
    tool_calls: List[Any]
    tool_call_id: str


class ChatCompletionChoice(TypedDict, total=False):
    index: int
    message: Dict[str, Any]
    finish_reason: Optional[str]


class ChatCompletion(TypedDict, total=False):
    id: str
    object: str
    created: int
    model: str
    choices: List[ChatCompletionChoice]
    usage: Usage


class ChatCompletionChunkChoice(TypedDict, total=False):
    index: int
    delta: Dict[str, Any]
    finish_reason: Optional[str]


class ChatCompletionChunk(TypedDict, total=False):
    id: str
    object: str
    created: int
    model: str
    choices: List[ChatCompletionChunkChoice]
    usage: Optional[Usage]


class Message(TypedDict, total=False):
    """Anthropic ``/v1/messages`` response."""

    id: str
    type: str
    role: str
    model: str
    content: List[Dict[str, Any]]
    stop_reason: Optional[str]
    usage: Dict[str, Any]


class MessageStreamEvent(TypedDict, total=False):
    """Anthropic stream event: ``type`` is message_start / content_block_delta / message_stop ..."""

    type: str


class ModelInfo(TypedDict, total=False):
    id: str
    name: str
    description: str
    category: str
    #: ``"offline"`` = temporarily offline (calls answer 503); absent = available.
    status: str
    #: Prices are whatever the API returns (1 USD = 100 credits); the SDK embeds no prices.
    pricing: Dict[str, Any]


class ModelList(TypedDict, total=False):
    object: str
    data: List[ModelInfo]
