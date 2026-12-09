# GENERATED FILE — do not edit by hand. Regenerate with `node scripts/gen/index.mjs` after updating spec/openapi.json.
# Source: spec/openapi.json — 129 capabilities.
# ruff: noqa
# fmt: off
"""Generated capability classes."""

from __future__ import annotations

from typing import Any, Dict, List, Literal, Optional, Union

from ._capability import (
    AsyncDirectCapability,
    AsyncTaskCapability,
    Descriptor,
    DirectCapability,
    TaskCapability,
    Uploadable,
    clean,
)
from ._http import AsyncHttp, RequestOptions, SyncHttp
from ._task import AsyncTask, OnUpdate, Task, TaskResult


class ElevenlabsSoundEffect(TaskCapability):
    """ElevenLabs SFX — Generate Sound Effect.

    ``POST /api/octoway/generator/elevenlabs``
    """

    D = Descriptor(id="elevenlabs/sound-effect", mode="async", method="POST", path="/api/octoway/generator/elevenlabs", query_path="/api/octoway/info/elevenlabs?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: str, duration: Optional[int] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: elevenlabs-sound-v2
            prompt: Sound effect description
            duration: Duration (sec) 1-30, default 5
        """
        return self._submit(clean({"model": model, "prompt": prompt, "duration": duration}, extra), request_options)

    def run(self, *, model: str, prompt: str, duration: Optional[int] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: elevenlabs-sound-v2
            prompt: Sound effect description
            duration: Duration (sec) 1-30, default 5
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "duration": duration}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class FfmpegBurnSubtitle(TaskCapability):
    """FFmpeg — Burn Subtitle.

    ``POST /v1/ffmpeg/burn_subtitle``
    """

    D = Descriptor(id="ffmpeg/burn_subtitle", mode="async", method="POST", path="/v1/ffmpeg/burn_subtitle", query_path="/v1/ffmpeg/info?id={id}", content_type="application/json")

    def submit(self, *, inputUrl: str, subtitleUrl: str, mode: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            subtitleUrl: Subtitle file URL (trusted allowlist domain); recognizes .srt / .ass / .vtt, other extensions treated as .srt
            mode: Mode: soft (mov_text switchable track, no re-encode, mp4 output) / hard (burned into pixels, video re-encoded, audio copied), default soft
            webhookUrl: Completion webhook URL (optional)
        """
        return self._submit(clean({"inputUrl": inputUrl, "subtitleUrl": subtitleUrl, "mode": mode, "webhookUrl": webhookUrl}, extra), request_options)

    def run(self, *, inputUrl: str, subtitleUrl: str, mode: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            subtitleUrl: Subtitle file URL (trusted allowlist domain); recognizes .srt / .ass / .vtt, other extensions treated as .srt
            mode: Mode: soft (mov_text switchable track, no re-encode, mp4 output) / hard (burned into pixels, video re-encoded, audio copied), default soft
            webhookUrl: Completion webhook URL (optional)
        """
        return self._run(
            clean({"inputUrl": inputUrl, "subtitleUrl": subtitleUrl, "mode": mode, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class FfmpegCompress(TaskCapability):
    """FFmpeg — Compress.

    ``POST /v1/ffmpeg/compress``
    """

    D = Descriptor(id="ffmpeg/compress", mode="async", method="POST", path="/v1/ffmpeg/compress", query_path="/v1/ffmpeg/info?id={id}", content_type="application/json")

    def submit(self, *, inputUrl: str, crf: Optional[int] = None, targetBitrate: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            crf: Quality [18,32], higher = smaller, default 26
            targetBitrate: Target bitrate [100k,8000k]; alternative to crf
            webhookUrl: Completion webhook URL (optional)
        """
        return self._submit(clean({"inputUrl": inputUrl, "crf": crf, "targetBitrate": targetBitrate, "webhookUrl": webhookUrl}, extra), request_options)

    def run(self, *, inputUrl: str, crf: Optional[int] = None, targetBitrate: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            crf: Quality [18,32], higher = smaller, default 26
            targetBitrate: Target bitrate [100k,8000k]; alternative to crf
            webhookUrl: Completion webhook URL (optional)
        """
        return self._run(
            clean({"inputUrl": inputUrl, "crf": crf, "targetBitrate": targetBitrate, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class FfmpegConcat(TaskCapability):
    """FFmpeg — Concat.

    ``POST /v1/ffmpeg/concat``
    """

    D = Descriptor(id="ffmpeg/concat", mode="async", method="POST", path="/v1/ffmpeg/concat", query_path="/v1/ffmpeg/info?id={id}", content_type="application/json")

    def submit(self, *, inputUrls: List[str], webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            inputUrls: Video URL array, 2-200; order is the concat order; mismatched codec/resolution is auto re-encoded to align
            webhookUrl: Completion webhook URL (optional)
        """
        return self._submit(clean({"inputUrls": inputUrls, "webhookUrl": webhookUrl}, extra), request_options)

    def run(self, *, inputUrls: List[str], webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            inputUrls: Video URL array, 2-200; order is the concat order; mismatched codec/resolution is auto re-encoded to align
            webhookUrl: Completion webhook URL (optional)
        """
        return self._run(
            clean({"inputUrls": inputUrls, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class FfmpegConcatTransition(TaskCapability):
    """FFmpeg — Concat with Transitions.

    ``POST /v1/ffmpeg/concat_transition``
    """

    D = Descriptor(id="ffmpeg/concat_transition", mode="async", method="POST", path="/v1/ffmpeg/concat_transition", query_path="/v1/ffmpeg/info?id={id}", content_type="application/json")

    def submit(self, *, inputUrls: List[str], transitions: List[Dict[str, Any]], headFadeInMs: Optional[int] = None, tailFadeOutMs: Optional[int] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            inputUrls: Video URL array, 2-500, in play order
            transitions: Per-seam transitions, length exactly inputUrls − 1; each { index: 0..N-2 ascending, kind: none / crossfade / dip, durationMs: ms (0 for none) }. crossfade shortens total length via overlap; dip is dip-to-black and keeps total length
            headFadeInMs: Head fade-in from black (ms), default 0; does not change total length
            tailFadeOutMs: Tail fade-out to black (ms), default 0; does not change total length
            webhookUrl: Completion webhook URL (optional)
        """
        return self._submit(clean({"inputUrls": inputUrls, "transitions": transitions, "headFadeInMs": headFadeInMs, "tailFadeOutMs": tailFadeOutMs, "webhookUrl": webhookUrl}, extra), request_options)

    def run(self, *, inputUrls: List[str], transitions: List[Dict[str, Any]], headFadeInMs: Optional[int] = None, tailFadeOutMs: Optional[int] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            inputUrls: Video URL array, 2-500, in play order
            transitions: Per-seam transitions, length exactly inputUrls − 1; each { index: 0..N-2 ascending, kind: none / crossfade / dip, durationMs: ms (0 for none) }. crossfade shortens total length via overlap; dip is dip-to-black and keeps total length
            headFadeInMs: Head fade-in from black (ms), default 0; does not change total length
            tailFadeOutMs: Tail fade-out to black (ms), default 0; does not change total length
            webhookUrl: Completion webhook URL (optional)
        """
        return self._run(
            clean({"inputUrls": inputUrls, "transitions": transitions, "headFadeInMs": headFadeInMs, "tailFadeOutMs": tailFadeOutMs, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class FfmpegExtractAudio(TaskCapability):
    """FFmpeg — Extract Audio.

    ``POST /v1/ffmpeg/extract_audio``
    """

    D = Descriptor(id="ffmpeg/extract_audio", mode="async", method="POST", path="/v1/ffmpeg/extract_audio", query_path="/v1/ffmpeg/info?id={id}", content_type="application/json")

    def submit(self, *, inputUrl: str, format: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            format: Audio format: mp3 / aac / wav, default mp3
            webhookUrl: Completion webhook URL (optional)
        """
        return self._submit(clean({"inputUrl": inputUrl, "format": format, "webhookUrl": webhookUrl}, extra), request_options)

    def run(self, *, inputUrl: str, format: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            format: Audio format: mp3 / aac / wav, default mp3
            webhookUrl: Completion webhook URL (optional)
        """
        return self._run(
            clean({"inputUrl": inputUrl, "format": format, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class FfmpegExtractFrame(TaskCapability):
    """FFmpeg — Extract Single Frame.

    ``POST /v1/ffmpeg/extract_frame``
    """

    D = Descriptor(id="ffmpeg/extract_frame", mode="async", method="POST", path="/v1/ffmpeg/extract_frame", query_path="/v1/ffmpeg/info?id={id}", content_type="application/json")

    def submit(self, *, inputUrl: str, position: Optional[Union[str, float]] = None, format: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            position: "last" for the last frame (default), or a number of seconds for that moment; a value past the duration falls back to the last frame
            format: Image format: png (default) / jpg
            webhookUrl: Completion webhook URL (optional)
        """
        return self._submit(clean({"inputUrl": inputUrl, "position": position, "format": format, "webhookUrl": webhookUrl}, extra), request_options)

    def run(self, *, inputUrl: str, position: Optional[Union[str, float]] = None, format: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            position: "last" for the last frame (default), or a number of seconds for that moment; a value past the duration falls back to the last frame
            format: Image format: png (default) / jpg
            webhookUrl: Completion webhook URL (optional)
        """
        return self._run(
            clean({"inputUrl": inputUrl, "position": position, "format": format, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class FfmpegFrames(TaskCapability):
    """FFmpeg — Extract Frames.

    ``POST /v1/ffmpeg/frames``
    """

    D = Descriptor(id="ffmpeg/frames", mode="async", method="POST", path="/v1/ffmpeg/frames", query_path="/v1/ffmpeg/info?id={id}", content_type="application/json")

    def submit(self, *, inputUrl: str, interval: Optional[float] = None, fps: Optional[float] = None, format: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            interval: Interval (sec) [0.5,60], default 1; or use fps
            fps: Frames per sec [0.1,5]; or use interval
            format: Image format: jpg / png, default jpg
            webhookUrl: Completion webhook URL (optional)
        """
        return self._submit(clean({"inputUrl": inputUrl, "interval": interval, "fps": fps, "format": format, "webhookUrl": webhookUrl}, extra), request_options)

    def run(self, *, inputUrl: str, interval: Optional[float] = None, fps: Optional[float] = None, format: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            interval: Interval (sec) [0.5,60], default 1; or use fps
            fps: Frames per sec [0.1,5]; or use interval
            format: Image format: jpg / png, default jpg
            webhookUrl: Completion webhook URL (optional)
        """
        return self._run(
            clean({"inputUrl": inputUrl, "interval": interval, "fps": fps, "format": format, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class FfmpegMux(TaskCapability):
    """FFmpeg — Mux Audio.

    ``POST /v1/ffmpeg/mux``
    """

    D = Descriptor(id="ffmpeg/mux", mode="async", method="POST", path="/v1/ffmpeg/mux", query_path="/v1/ffmpeg/info?id={id}", content_type="application/json")

    def submit(self, *, inputUrl: str, audioUrl: str, mode: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            audioUrl: Audio URL (allowlist domain)
            mode: replace / add audio track, default replace
            webhookUrl: Completion webhook URL (optional)
        """
        return self._submit(clean({"inputUrl": inputUrl, "audioUrl": audioUrl, "mode": mode, "webhookUrl": webhookUrl}, extra), request_options)

    def run(self, *, inputUrl: str, audioUrl: str, mode: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            audioUrl: Audio URL (allowlist domain)
            mode: replace / add audio track, default replace
            webhookUrl: Completion webhook URL (optional)
        """
        return self._run(
            clean({"inputUrl": inputUrl, "audioUrl": audioUrl, "mode": mode, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class FfmpegMuxTimeline(TaskCapability):
    """FFmpeg — Timeline Audio Mux.

    ``POST /v1/ffmpeg/mux_timeline``
    """

    D = Descriptor(id="ffmpeg/mux_timeline", mode="async", method="POST", path="/v1/ffmpeg/mux_timeline", query_path="/v1/ffmpeg/info?id={id}", content_type="application/json")

    def submit(self, *, inputUrl: str, audioUrls: List[str], offsets: List[float], mode: Optional[str] = None, keepVideoLength: Optional[bool] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            audioUrls: Audio URL array, 1-100, all on allowlist domains
            offsets: Start offset (sec) per audio; length must equal audioUrls, non-negative and non-decreasing
            mode: replace drops the original track (default) / add mixes with it (auto-falls back to replace when the video has no audio track)
            keepVideoLength: Whether output equals the video length: true (default) pads silence if short, trims if long; false leaves it unconstrained
            webhookUrl: Completion webhook URL (optional)
        """
        return self._submit(clean({"inputUrl": inputUrl, "audioUrls": audioUrls, "offsets": offsets, "mode": mode, "keepVideoLength": keepVideoLength, "webhookUrl": webhookUrl}, extra), request_options)

    def run(self, *, inputUrl: str, audioUrls: List[str], offsets: List[float], mode: Optional[str] = None, keepVideoLength: Optional[bool] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            audioUrls: Audio URL array, 1-100, all on allowlist domains
            offsets: Start offset (sec) per audio; length must equal audioUrls, non-negative and non-decreasing
            mode: replace drops the original track (default) / add mixes with it (auto-falls back to replace when the video has no audio track)
            keepVideoLength: Whether output equals the video length: true (default) pads silence if short, trims if long; false leaves it unconstrained
            webhookUrl: Completion webhook URL (optional)
        """
        return self._run(
            clean({"inputUrl": inputUrl, "audioUrls": audioUrls, "offsets": offsets, "mode": mode, "keepVideoLength": keepVideoLength, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class FfmpegOverlayText(TaskCapability):
    """FFmpeg — Character Nameplate.

    ``POST /v1/ffmpeg/overlay_text``
    """

    D = Descriptor(id="ffmpeg/overlay_text", mode="async", method="POST", path="/v1/ffmpeg/overlay_text", query_path="/v1/ffmpeg/info?id={id}", content_type="application/json")

    def submit(self, *, inputUrl: str, overlays: List[Dict[str, Any]], webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            overlays: Nameplate array, 1-4 items; each { style: style name (currently only nameplate), startMs: appearance time in ms (>=0), durationMs: display length in ms (>0), slot: vertical slot 0-3 (default 0, no duplicates within one request), title: character name (required, single line <=64 chars), subtitle: role subtitle (optional, single line <=64 chars), align: horizontal alignment (optional, left / right / center, default left; title and subtitle align together, right uses the same margin as left) }. A window past the video end is clamped to the tail; an item starting after the end is silently dropped
            webhookUrl: Completion webhook URL (optional)
        """
        return self._submit(clean({"inputUrl": inputUrl, "overlays": overlays, "webhookUrl": webhookUrl}, extra), request_options)

    def run(self, *, inputUrl: str, overlays: List[Dict[str, Any]], webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            overlays: Nameplate array, 1-4 items; each { style: style name (currently only nameplate), startMs: appearance time in ms (>=0), durationMs: display length in ms (>0), slot: vertical slot 0-3 (default 0, no duplicates within one request), title: character name (required, single line <=64 chars), subtitle: role subtitle (optional, single line <=64 chars), align: horizontal alignment (optional, left / right / center, default left; title and subtitle align together, right uses the same margin as left) }. A window past the video end is clamped to the tail; an item starting after the end is silently dropped
            webhookUrl: Completion webhook URL (optional)
        """
        return self._run(
            clean({"inputUrl": inputUrl, "overlays": overlays, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class FfmpegProbe(TaskCapability):
    """FFmpeg — Media Probe.

    ``POST /v1/ffmpeg/probe``
    """

    D = Descriptor(id="ffmpeg/probe", mode="async", method="POST", path="/v1/ffmpeg/probe", query_path="/v1/ffmpeg/info?id={id}", content_type="application/json")

    def submit(self, *, inputUrl: str, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
        """
        return self._submit(clean({"inputUrl": inputUrl}, extra), request_options)

    def run(self, *, inputUrl: str, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
        """
        return self._run(
            clean({"inputUrl": inputUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class FfmpegQc(TaskCapability):
    """FFmpeg — Deep QC.

    ``POST /v1/ffmpeg/qc``
    """

    D = Descriptor(id="ffmpeg/qc", mode="async", method="POST", path="/v1/ffmpeg/qc", query_path="/v1/ffmpeg/info?id={id}", content_type="application/json")

    def submit(self, *, inputUrl: str, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            webhookUrl: Completion webhook URL (optional)
        """
        return self._submit(clean({"inputUrl": inputUrl, "webhookUrl": webhookUrl}, extra), request_options)

    def run(self, *, inputUrl: str, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            webhookUrl: Completion webhook URL (optional)
        """
        return self._run(
            clean({"inputUrl": inputUrl, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class FfmpegScale(TaskCapability):
    """FFmpeg — Scale.

    ``POST /v1/ffmpeg/scale``
    """

    D = Descriptor(id="ffmpeg/scale", mode="async", method="POST", path="/v1/ffmpeg/scale", query_path="/v1/ffmpeg/info?id={id}", content_type="application/json")

    def submit(self, *, inputUrl: str, resolution: str, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            resolution: Target: 480p / 720p / 1080p
            webhookUrl: Completion webhook URL (optional)
        """
        return self._submit(clean({"inputUrl": inputUrl, "resolution": resolution, "webhookUrl": webhookUrl}, extra), request_options)

    def run(self, *, inputUrl: str, resolution: str, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            resolution: Target: 480p / 720p / 1080p
            webhookUrl: Completion webhook URL (optional)
        """
        return self._run(
            clean({"inputUrl": inputUrl, "resolution": resolution, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class FfmpegThumbnail(TaskCapability):
    """FFmpeg — Thumbnail.

    ``POST /v1/ffmpeg/thumbnail``
    """

    D = Descriptor(id="ffmpeg/thumbnail", mode="async", method="POST", path="/v1/ffmpeg/thumbnail", query_path="/v1/ffmpeg/info?id={id}", content_type="application/json")

    def submit(self, *, inputUrl: str, time: Optional[float] = None, format: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            time: Capture time (sec, >=0), default 0
            format: Image format: jpg / png, default jpg
            webhookUrl: Completion webhook URL (optional)
        """
        return self._submit(clean({"inputUrl": inputUrl, "time": time, "format": format, "webhookUrl": webhookUrl}, extra), request_options)

    def run(self, *, inputUrl: str, time: Optional[float] = None, format: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            time: Capture time (sec, >=0), default 0
            format: Image format: jpg / png, default jpg
            webhookUrl: Completion webhook URL (optional)
        """
        return self._run(
            clean({"inputUrl": inputUrl, "time": time, "format": format, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class FfmpegToGif(TaskCapability):
    """FFmpeg — Video to GIF.

    ``POST /v1/ffmpeg/to_gif``
    """

    D = Descriptor(id="ffmpeg/to_gif", mode="async", method="POST", path="/v1/ffmpeg/to_gif", query_path="/v1/ffmpeg/info?id={id}", content_type="application/json")

    def submit(self, *, inputUrl: str, fps: Optional[int] = None, width: Optional[int] = None, start: Optional[float] = None, duration: Optional[float] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            fps: FPS [5,25], default 12
            width: Width px [160,720], aspect-kept, default 480
            start: Start sec, default 0
            duration: Clip length (sec), default full length
            webhookUrl: Completion webhook URL (optional)
        """
        return self._submit(clean({"inputUrl": inputUrl, "fps": fps, "width": width, "start": start, "duration": duration, "webhookUrl": webhookUrl}, extra), request_options)

    def run(self, *, inputUrl: str, fps: Optional[int] = None, width: Optional[int] = None, start: Optional[float] = None, duration: Optional[float] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            fps: FPS [5,25], default 12
            width: Width px [160,720], aspect-kept, default 480
            start: Start sec, default 0
            duration: Clip length (sec), default full length
            webhookUrl: Completion webhook URL (optional)
        """
        return self._run(
            clean({"inputUrl": inputUrl, "fps": fps, "width": width, "start": start, "duration": duration, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class FfmpegTranscode(TaskCapability):
    """FFmpeg — Transcode.

    ``POST /v1/ffmpeg/transcode``
    """

    D = Descriptor(id="ffmpeg/transcode", mode="async", method="POST", path="/v1/ffmpeg/transcode", query_path="/v1/ffmpeg/info?id={id}", content_type="application/json")

    def submit(self, *, inputUrl: str, format: Optional[str] = None, vcodec: Optional[str] = None, acodec: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            format: Container: mp4 / webm / mkv, default mp4
            vcodec: Video codec: h264 / h265 / vp9, default h264
            acodec: Audio codec: aac / opus / copy, default aac
            webhookUrl: Completion webhook URL (optional)
        """
        return self._submit(clean({"inputUrl": inputUrl, "format": format, "vcodec": vcodec, "acodec": acodec, "webhookUrl": webhookUrl}, extra), request_options)

    def run(self, *, inputUrl: str, format: Optional[str] = None, vcodec: Optional[str] = None, acodec: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            format: Container: mp4 / webm / mkv, default mp4
            vcodec: Video codec: h264 / h265 / vp9, default h264
            acodec: Audio codec: aac / opus / copy, default aac
            webhookUrl: Completion webhook URL (optional)
        """
        return self._run(
            clean({"inputUrl": inputUrl, "format": format, "vcodec": vcodec, "acodec": acodec, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class FfmpegTrim(TaskCapability):
    """FFmpeg — Trim.

    ``POST /v1/ffmpeg/trim``
    """

    D = Descriptor(id="ffmpeg/trim", mode="async", method="POST", path="/v1/ffmpeg/trim", query_path="/v1/ffmpeg/info?id={id}", content_type="application/json")

    def submit(self, *, inputUrl: str, start: float, end: float, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            start: Start time (sec, >=0)
            end: End time (sec, >start)
            webhookUrl: Completion webhook URL (optional)
        """
        return self._submit(clean({"inputUrl": inputUrl, "start": start, "end": end, "webhookUrl": webhookUrl}, extra), request_options)

    def run(self, *, inputUrl: str, start: float, end: float, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            start: Start time (sec, >=0)
            end: End time (sec, >start)
            webhookUrl: Completion webhook URL (optional)
        """
        return self._run(
            clean({"inputUrl": inputUrl, "start": start, "end": end, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class FfmpegUpload(TaskCapability):
    """FFmpeg — Upload File.

    ``POST /v1/ffmpeg/upload``
    """

    D = Descriptor(id="ffmpeg/upload", mode="async", method="POST", path="/v1/ffmpeg/upload", query_path="/v1/ffmpeg/info?id={id}", content_type="multipart/form-data", file_fields=("file",))

    def submit(self, *, file: Uploadable, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            file: Media file, <=200MB (multipart form field)
        """
        return self._submit(clean({"file": file}, extra), request_options)

    def run(self, *, file: Uploadable, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            file: Media file, <=200MB (multipart form field)
        """
        return self._run(
            clean({"file": file}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class FfmpegWatermark(TaskCapability):
    """FFmpeg — Watermark.

    ``POST /v1/ffmpeg/watermark``
    """

    D = Descriptor(id="ffmpeg/watermark", mode="async", method="POST", path="/v1/ffmpeg/watermark", query_path="/v1/ffmpeg/info?id={id}", content_type="application/json")

    def submit(self, *, inputUrl: str, imageUrl: str, position: Optional[str] = None, opacity: Optional[float] = None, margin: Optional[int] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            imageUrl: Watermark image URL (allowlist domain)
            position: Position: tl / tr / bl / br / center, default br
            opacity: Opacity [0,1], default 1.0
            margin: Margin px [0,200], default 10
            webhookUrl: Completion webhook URL (optional)
        """
        return self._submit(clean({"inputUrl": inputUrl, "imageUrl": imageUrl, "position": position, "opacity": opacity, "margin": margin, "webhookUrl": webhookUrl}, extra), request_options)

    def run(self, *, inputUrl: str, imageUrl: str, position: Optional[str] = None, opacity: Optional[float] = None, margin: Optional[int] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            imageUrl: Watermark image URL (allowlist domain)
            position: Position: tl / tr / bl / br / center, default br
            opacity: Opacity [0,1], default 1.0
            margin: Margin px [0,200], default 10
            webhookUrl: Completion webhook URL (optional)
        """
        return self._run(
            clean({"inputUrl": inputUrl, "imageUrl": imageUrl, "position": position, "opacity": opacity, "margin": margin, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class GrokGrokImagineVideo(TaskCapability):
    """Grok Video — grok-imagine-video.

    ``POST /api/octoway/generator/grok``
    """

    D = Descriptor(id="grok/grok-imagine-video", mode="async", method="POST", path="/api/octoway/generator/grok", query_path="/api/octoway/info/grok?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[str]] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, mode: Optional[str] = None, nsfwChecker: Optional[bool] = None, callBackUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Fixed: grok-imagine-video
            prompt: Video description
            imageUrls: Image-to-video reference image(s), multiple supported (optional).
            duration: Duration (sec), custom >=1, default 6; directly affects billing.
            resolution: 480p / 720p only (invalid falls back to 480p), default 480p.
            aspectRatio: Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9
            mode: fun / normal / spicy (invalid ignored)
            nsfwChecker: Enable NSFW check, default false
            callBackUrl: Completion callback URL
        """
        return self._submit(clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "mode": mode, "nsfwChecker": nsfwChecker, "callBackUrl": callBackUrl}, extra), request_options)

    def run(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[str]] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, mode: Optional[str] = None, nsfwChecker: Optional[bool] = None, callBackUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Fixed: grok-imagine-video
            prompt: Video description
            imageUrls: Image-to-video reference image(s), multiple supported (optional).
            duration: Duration (sec), custom >=1, default 6; directly affects billing.
            resolution: 480p / 720p only (invalid falls back to 480p), default 480p.
            aspectRatio: Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9
            mode: fun / normal / spicy (invalid ignored)
            nsfwChecker: Enable NSFW check, default false
            callBackUrl: Completion callback URL
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "mode": mode, "nsfwChecker": nsfwChecker, "callBackUrl": callBackUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class GrokGrokImagineVideo15Preview(TaskCapability):
    """Grok Video — grok-imagine-video-1.5-preview.

    ``POST /api/octoway/generator/grok``
    """

    D = Descriptor(id="grok/grok-imagine-video-1.5-preview", mode="async", method="POST", path="/api/octoway/generator/grok", query_path="/api/octoway/info/grok?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[str]] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, mode: Optional[str] = None, nsfwChecker: Optional[bool] = None, callBackUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Fixed: grok-imagine-video-1.5-preview
            prompt: Video description
            imageUrls: Image-to-video reference image, single only (optional).
            duration: Duration (sec), custom >=1, default 6; directly affects billing.
            resolution: 480p / 720p only (invalid falls back to 480p), default 480p.
            aspectRatio: Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9
            mode: fun / normal / spicy (invalid ignored)
            nsfwChecker: Enable NSFW check, default false
            callBackUrl: Completion callback URL
        """
        return self._submit(clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "mode": mode, "nsfwChecker": nsfwChecker, "callBackUrl": callBackUrl}, extra), request_options)

    def run(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[str]] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, mode: Optional[str] = None, nsfwChecker: Optional[bool] = None, callBackUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Fixed: grok-imagine-video-1.5-preview
            prompt: Video description
            imageUrls: Image-to-video reference image, single only (optional).
            duration: Duration (sec), custom >=1, default 6; directly affects billing.
            resolution: 480p / 720p only (invalid falls back to 480p), default 480p.
            aspectRatio: Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9
            mode: fun / normal / spicy (invalid ignored)
            nsfwChecker: Enable NSFW check, default false
            callBackUrl: Completion callback URL
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "mode": mode, "nsfwChecker": nsfwChecker, "callBackUrl": callBackUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class GrokGrokVideo15Max(TaskCapability):
    """Grok Video — grok-video-1.5-max.

    ``POST /api/octoway/generator/grok``
    """

    D = Descriptor(id="grok/grok-video-1.5-max", mode="async", method="POST", path="/api/octoway/generator/grok", query_path="/api/octoway/info/grok?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[str]] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, mode: Optional[str] = None, nsfwChecker: Optional[bool] = None, callBackUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Fixed: grok-video-1.5-max
            prompt: Video description
            imageUrls: First-frame reference image for image-to-video (optional).
            duration: Duration (sec), custom >=1, default 6; directly affects billing.
            resolution: 480p / 540p / 720p / 1080p, default 480p.
            aspectRatio: Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9
            mode: fun / normal / spicy (invalid ignored)
            nsfwChecker: Enable NSFW check, default false
            callBackUrl: Completion callback URL
        """
        return self._submit(clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "mode": mode, "nsfwChecker": nsfwChecker, "callBackUrl": callBackUrl}, extra), request_options)

    def run(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[str]] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, mode: Optional[str] = None, nsfwChecker: Optional[bool] = None, callBackUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Fixed: grok-video-1.5-max
            prompt: Video description
            imageUrls: First-frame reference image for image-to-video (optional).
            duration: Duration (sec), custom >=1, default 6; directly affects billing.
            resolution: 480p / 540p / 720p / 1080p, default 480p.
            aspectRatio: Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9
            mode: fun / normal / spicy (invalid ignored)
            nsfwChecker: Enable NSFW check, default false
            callBackUrl: Completion callback URL
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "mode": mode, "nsfwChecker": nsfwChecker, "callBackUrl": callBackUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class GrokGrokVideo15Pro(TaskCapability):
    """Grok Video — grok-video-1.5-pro.

    ``POST /api/octoway/generator/grok``
    """

    D = Descriptor(id="grok/grok-video-1.5-pro", mode="async", method="POST", path="/api/octoway/generator/grok", query_path="/api/octoway/info/grok?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[str]] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, mode: Optional[str] = None, nsfwChecker: Optional[bool] = None, callBackUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Fixed: grok-video-1.5-pro
            prompt: Video description
            imageUrls: First-frame reference image for image-to-video (optional).
            duration: Duration (sec), custom >=1, default 6; directly affects billing.
            resolution: 480p / 540p / 720p / 1080p, default 480p.
            aspectRatio: Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9
            mode: fun / normal / spicy (invalid ignored)
            nsfwChecker: Enable NSFW check, default false
            callBackUrl: Completion callback URL
        """
        return self._submit(clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "mode": mode, "nsfwChecker": nsfwChecker, "callBackUrl": callBackUrl}, extra), request_options)

    def run(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[str]] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, mode: Optional[str] = None, nsfwChecker: Optional[bool] = None, callBackUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Fixed: grok-video-1.5-pro
            prompt: Video description
            imageUrls: First-frame reference image for image-to-video (optional).
            duration: Duration (sec), custom >=1, default 6; directly affects billing.
            resolution: 480p / 540p / 720p / 1080p, default 480p.
            aspectRatio: Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9
            mode: fun / normal / spicy (invalid ignored)
            nsfwChecker: Enable NSFW check, default false
            callBackUrl: Completion callback URL
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "mode": mode, "nsfwChecker": nsfwChecker, "callBackUrl": callBackUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class GrokGrokVideo3Max(TaskCapability):
    """Grok Video — grok-video-3-max.

    ``POST /api/octoway/generator/grok``
    """

    D = Descriptor(id="grok/grok-video-3-max", mode="async", method="POST", path="/api/octoway/generator/grok", query_path="/api/octoway/info/grok?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[str]] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, mode: Optional[str] = None, nsfwChecker: Optional[bool] = None, callBackUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Fixed: grok-video-3-max
            prompt: Video description
            imageUrls: Optional first-frame reference image.
            duration: Fixed 15s (input ignored).
            resolution: 480p / 540p / 720p / 1080p, default 480p.
            aspectRatio: Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9
            mode: fun / normal / spicy (invalid ignored)
            nsfwChecker: Enable NSFW check, default false
            callBackUrl: Completion callback URL
        """
        return self._submit(clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "mode": mode, "nsfwChecker": nsfwChecker, "callBackUrl": callBackUrl}, extra), request_options)

    def run(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[str]] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, mode: Optional[str] = None, nsfwChecker: Optional[bool] = None, callBackUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Fixed: grok-video-3-max
            prompt: Video description
            imageUrls: Optional first-frame reference image.
            duration: Fixed 15s (input ignored).
            resolution: 480p / 540p / 720p / 1080p, default 480p.
            aspectRatio: Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9
            mode: fun / normal / spicy (invalid ignored)
            nsfwChecker: Enable NSFW check, default false
            callBackUrl: Completion callback URL
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "mode": mode, "nsfwChecker": nsfwChecker, "callBackUrl": callBackUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class GrokGrokVideo3Pro(TaskCapability):
    """Grok Video — grok-video-3-pro.

    ``POST /api/octoway/generator/grok``
    """

    D = Descriptor(id="grok/grok-video-3-pro", mode="async", method="POST", path="/api/octoway/generator/grok", query_path="/api/octoway/info/grok?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[str]] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, mode: Optional[str] = None, nsfwChecker: Optional[bool] = None, callBackUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Fixed: grok-video-3-pro
            prompt: Video description
            imageUrls: Optional first-frame reference image.
            duration: Fixed 10s (input ignored).
            resolution: 480p / 540p / 720p / 1080p, default 480p.
            aspectRatio: Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9
            mode: fun / normal / spicy (invalid ignored)
            nsfwChecker: Enable NSFW check, default false
            callBackUrl: Completion callback URL
        """
        return self._submit(clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "mode": mode, "nsfwChecker": nsfwChecker, "callBackUrl": callBackUrl}, extra), request_options)

    def run(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[str]] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, mode: Optional[str] = None, nsfwChecker: Optional[bool] = None, callBackUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Fixed: grok-video-3-pro
            prompt: Video description
            imageUrls: Optional first-frame reference image.
            duration: Fixed 10s (input ignored).
            resolution: 480p / 540p / 720p / 1080p, default 480p.
            aspectRatio: Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9
            mode: fun / normal / spicy (invalid ignored)
            nsfwChecker: Enable NSFW check, default false
            callBackUrl: Completion callback URL
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "mode": mode, "nsfwChecker": nsfwChecker, "callBackUrl": callBackUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class HappywanImageToVideo(TaskCapability):
    """HappyWan Video — Image / First-Last Frame Video.

    ``POST /api/octoway/generator/happywan``
    """

    D = Descriptor(id="happywan/image-to-video", mode="async", method="POST", path="/api/octoway/generator/happywan", query_path="/api/octoway/info/happywan?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: Optional[str] = None, firstFrameUrl: str, lastFrameUrl: Optional[str] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, generateAudio: Optional[bool] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: happywan-1.0 / happywan-1.0-prime (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            firstFrameUrl: First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls
            lastFrameUrl: Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 480P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            generateAudio: Whether to generate audio (optional; only happywan-1.0 / happywan-1.0-prime; omitted = the model's default behaviour; same price with or without audio)
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return self._submit(clean({"model": model, "prompt": prompt, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "generateAudio": generateAudio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options)

    def run(self, *, model: str, prompt: Optional[str] = None, firstFrameUrl: str, lastFrameUrl: Optional[str] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, generateAudio: Optional[bool] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: happywan-1.0 / happywan-1.0-prime (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            firstFrameUrl: First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls
            lastFrameUrl: Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 480P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            generateAudio: Whether to generate audio (optional; only happywan-1.0 / happywan-1.0-prime; omitted = the model's default behaviour; same price with or without audio)
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "generateAudio": generateAudio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class HappywanReferenceToVideo(TaskCapability):
    """HappyWan Video — Reference to Video.

    ``POST /api/octoway/generator/happywan``
    """

    D = Descriptor(id="happywan/reference-to-video", mode="async", method="POST", path="/api/octoway/generator/happywan", query_path="/api/octoway/info/happywan?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[Any]] = None, videoUrls: Optional[List[Any]] = None, audioUrls: Optional[List[Any]] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, generateAudio: Optional[bool] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: happywan-1.0 / happywan-1.0-prime (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            imageUrls: Reference image URL array (≤50, publicly reachable); send at least one of imageUrls / videoUrls
            videoUrls: Reference video URL (≤10; only happywan-1.0 / happywan-1.0-prime; billed at the "with reference video" tier)
            audioUrls: Reference audio URL array (≤10, publicly reachable); must be sent together with imageUrls / videoUrls, audio alone cannot drive a video
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 480P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio: 21:9 / 16:9 / 9:16 / 3:2 / 2:3 / 3:4 / 4:3 / 1:1 / adaptive (adaptive = the model picks the frame)
            generateAudio: Whether to generate audio (optional; only happywan-1.0 / happywan-1.0-prime; omitted = the model's default behaviour; same price with or without audio)
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return self._submit(clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "videoUrls": videoUrls, "audioUrls": audioUrls, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "generateAudio": generateAudio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options)

    def run(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[Any]] = None, videoUrls: Optional[List[Any]] = None, audioUrls: Optional[List[Any]] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, generateAudio: Optional[bool] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: happywan-1.0 / happywan-1.0-prime (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            imageUrls: Reference image URL array (≤50, publicly reachable); send at least one of imageUrls / videoUrls
            videoUrls: Reference video URL (≤10; only happywan-1.0 / happywan-1.0-prime; billed at the "with reference video" tier)
            audioUrls: Reference audio URL array (≤10, publicly reachable); must be sent together with imageUrls / videoUrls, audio alone cannot drive a video
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 480P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio: 21:9 / 16:9 / 9:16 / 3:2 / 2:3 / 3:4 / 4:3 / 1:1 / adaptive (adaptive = the model picks the frame)
            generateAudio: Whether to generate audio (optional; only happywan-1.0 / happywan-1.0-prime; omitted = the model's default behaviour; same price with or without audio)
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "videoUrls": videoUrls, "audioUrls": audioUrls, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "generateAudio": generateAudio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class HappywanTextToVideo(TaskCapability):
    """HappyWan Video — Text to Video.

    ``POST /api/octoway/generator/happywan``
    """

    D = Descriptor(id="happywan/text-to-video", mode="async", method="POST", path="/api/octoway/generator/happywan", query_path="/api/octoway/info/happywan?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: str, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, generateAudio: Optional[bool] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: happywan-1.0 / happywan-1.0-prime (see the sub-model table below)
            prompt: Video description (required for text-to-video)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 480P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio: 21:9 / 16:9 / 9:16 / 3:2 / 2:3 / 3:4 / 4:3 / 1:1 / adaptive (adaptive = the model picks the frame)
            generateAudio: Whether to generate audio (optional; only happywan-1.0 / happywan-1.0-prime; omitted = the model's default behaviour; same price with or without audio)
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return self._submit(clean({"model": model, "prompt": prompt, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "generateAudio": generateAudio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options)

    def run(self, *, model: str, prompt: str, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, generateAudio: Optional[bool] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: happywan-1.0 / happywan-1.0-prime (see the sub-model table below)
            prompt: Video description (required for text-to-video)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 480P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio: 21:9 / 16:9 / 9:16 / 3:2 / 2:3 / 3:4 / 4:3 / 1:1 / adaptive (adaptive = the model picks the frame)
            generateAudio: Whether to generate audio (optional; only happywan-1.0 / happywan-1.0-prime; omitted = the model's default behaviour; same price with or without audio)
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "generateAudio": generateAudio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class HunyuanImage3d(TaskCapability):
    """Tencent Hunyuan Image · 3D — 3D Model Generation.

    ``POST /api/octoway/generator/hunyuan``
    """

    D = Descriptor(id="hunyuan-image/3d", mode="async", method="POST", path="/api/octoway/generator/hunyuan", query_path="/api/octoway/info/hunyuan?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[Any]] = None, seed: Optional[int] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: hunyuan-3d-3.1 / hunyuan-3d-3.1-geometry
            prompt: Text description (or imageUrls)
            imageUrls: A single reference image (array with 1 item; or prompt)
            seed: Random seed (optional)
        """
        return self._submit(clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "seed": seed}, extra), request_options)

    def run(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[Any]] = None, seed: Optional[int] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: hunyuan-3d-3.1 / hunyuan-3d-3.1-geometry
            prompt: Text description (or imageUrls)
            imageUrls: A single reference image (array with 1 item; or prompt)
            seed: Random seed (optional)
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "seed": seed}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class HunyuanImageImageToImage(TaskCapability):
    """Tencent Hunyuan Image · 3D — Reference to Image.

    ``POST /api/octoway/generator/hunyuan``
    """

    D = Descriptor(id="hunyuan-image/image-to-image", mode="async", method="POST", path="/api/octoway/generator/hunyuan", query_path="/api/octoway/info/hunyuan?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: Optional[str] = None, imageUrls: List[Any], aspectRatio: Optional[str] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: hunyuan-image-3.5-preview / hunyuan-image-3.0
            prompt: Image description (optional)
            imageUrls: Reference image URL array (publicly reachable); limit per the table
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return self._submit(clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "aspectRatio": aspectRatio, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options)

    def run(self, *, model: str, prompt: Optional[str] = None, imageUrls: List[Any], aspectRatio: Optional[str] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: hunyuan-image-3.5-preview / hunyuan-image-3.0
            prompt: Image description (optional)
            imageUrls: Reference image URL array (publicly reachable); limit per the table
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "aspectRatio": aspectRatio, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class HunyuanImagePanorama(TaskCapability):
    """Tencent Hunyuan Image · 3D — Panorama.

    ``POST /api/octoway/generator/hunyuan``
    """

    D = Descriptor(id="hunyuan-image/panorama", mode="async", method="POST", path="/api/octoway/generator/hunyuan", query_path="/api/octoway/info/hunyuan?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: str, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Fixed hunyuan-world-panorama-2.1
            prompt: Scene description
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return self._submit(clean({"model": model, "prompt": prompt, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options)

    def run(self, *, model: str, prompt: str, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Fixed hunyuan-world-panorama-2.1
            prompt: Scene description
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class HunyuanImageTextToImage(TaskCapability):
    """Tencent Hunyuan Image · 3D — Text to Image.

    ``POST /api/octoway/generator/hunyuan``
    """

    D = Descriptor(id="hunyuan-image/text-to-image", mode="async", method="POST", path="/api/octoway/generator/hunyuan", query_path="/api/octoway/info/hunyuan?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: str, aspectRatio: Optional[str] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: hunyuan-image-3.5-preview / hunyuan-image-3.0
            prompt: Image description
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return self._submit(clean({"model": model, "prompt": prompt, "aspectRatio": aspectRatio, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options)

    def run(self, *, model: str, prompt: str, aspectRatio: Optional[str] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: hunyuan-image-3.5-preview / hunyuan-image-3.0
            prompt: Image description
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "aspectRatio": aspectRatio, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class HunyuanImageToVideo(TaskCapability):
    """Tencent HunyuanVideo — Image / First-Last Frame Video.

    ``POST /api/octoway/generator/hunyuan``
    """

    D = Descriptor(id="hunyuan/image-to-video", mode="async", method="POST", path="/api/octoway/generator/hunyuan", query_path="/api/octoway/info/hunyuan?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: Optional[str] = None, firstFrameUrl: str, lastFrameUrl: Optional[str] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: hunyuan-video-1.5 (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            firstFrameUrl: First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls
            lastFrameUrl: Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return self._submit(clean({"model": model, "prompt": prompt, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options)

    def run(self, *, model: str, prompt: Optional[str] = None, firstFrameUrl: str, lastFrameUrl: Optional[str] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: hunyuan-video-1.5 (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            firstFrameUrl: First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls
            lastFrameUrl: Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class HunyuanTextToVideo(TaskCapability):
    """Tencent HunyuanVideo — Text to Video.

    ``POST /api/octoway/generator/hunyuan``
    """

    D = Descriptor(id="hunyuan/text-to-video", mode="async", method="POST", path="/api/octoway/generator/hunyuan", query_path="/api/octoway/info/hunyuan?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: str, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: hunyuan-video-1.5 (see the sub-model table below)
            prompt: Video description (required for text-to-video)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio, e.g. 16:9 / 9:16 / 1:1
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return self._submit(clean({"model": model, "prompt": prompt, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options)

    def run(self, *, model: str, prompt: str, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: hunyuan-video-1.5 (see the sub-model table below)
            prompt: Video description (required for text-to-video)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio, e.g. 16:9 / 9:16 / 1:1
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class KlingImageImageToImage(TaskCapability):
    """Kling Image — Reference to Image.

    ``POST /api/octoway/generator/kling``
    """

    D = Descriptor(id="kling-image/image-to-image", mode="async", method="POST", path="/api/octoway/generator/kling", query_path="/api/octoway/info/kling?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: Optional[str] = None, imageUrls: List[Any], resolution: Optional[str] = None, aspectRatio: Optional[str] = None, numImages: Optional[int] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1
            prompt: Image description (optional)
            imageUrls: Reference image URL array (publicly reachable); limit per the table
            resolution: 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1 (others use the default output and reject it)
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            numImages: Number of images 1-9, billed per image, default 1 (only kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1)
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return self._submit(clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "resolution": resolution, "aspectRatio": aspectRatio, "numImages": numImages, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options)

    def run(self, *, model: str, prompt: Optional[str] = None, imageUrls: List[Any], resolution: Optional[str] = None, aspectRatio: Optional[str] = None, numImages: Optional[int] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1
            prompt: Image description (optional)
            imageUrls: Reference image URL array (publicly reachable); limit per the table
            resolution: 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1 (others use the default output and reject it)
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            numImages: Number of images 1-9, billed per image, default 1 (only kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1)
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "resolution": resolution, "aspectRatio": aspectRatio, "numImages": numImages, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class KlingImageTextToImage(TaskCapability):
    """Kling Image — Text to Image.

    ``POST /api/octoway/generator/kling``
    """

    D = Descriptor(id="kling-image/text-to-image", mode="async", method="POST", path="/api/octoway/generator/kling", query_path="/api/octoway/info/kling?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: str, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, numImages: Optional[int] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1
            prompt: Image description
            resolution: 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1 (others use the default output and reject it)
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            numImages: Number of images 1-9, billed per image, default 1 (only kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1)
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return self._submit(clean({"model": model, "prompt": prompt, "resolution": resolution, "aspectRatio": aspectRatio, "numImages": numImages, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options)

    def run(self, *, model: str, prompt: str, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, numImages: Optional[int] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1
            prompt: Image description
            resolution: 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1 (others use the default output and reject it)
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            numImages: Number of images 1-9, billed per image, default 1 (only kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1)
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "resolution": resolution, "aspectRatio": aspectRatio, "numImages": numImages, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class KlingImageToVideo(TaskCapability):
    """Kling — Image / First-Last Frame Video.

    ``POST /api/octoway/generator/kling``
    """

    D = Descriptor(id="kling/image-to-video", mode="async", method="POST", path="/api/octoway/generator/kling", query_path="/api/octoway/info/kling?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: Optional[str] = None, firstFrameUrl: str, lastFrameUrl: Optional[str] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, generateAudio: Optional[bool] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: kling-3.0-turbo / kling-3.0-omni / kling-3.0 / kling-o1 / kling-2.6 / kling-2.5-turbo / kling-2.1 / kling-2.0 / kling-1.6 (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            firstFrameUrl: First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls
            lastFrameUrl: Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            generateAudio: Whether to generate audio, default false (only kling-3.0-omni / kling-3.0 / kling-2.6; billed at the audio tier)
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return self._submit(clean({"model": model, "prompt": prompt, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "generateAudio": generateAudio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options)

    def run(self, *, model: str, prompt: Optional[str] = None, firstFrameUrl: str, lastFrameUrl: Optional[str] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, generateAudio: Optional[bool] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: kling-3.0-turbo / kling-3.0-omni / kling-3.0 / kling-o1 / kling-2.6 / kling-2.5-turbo / kling-2.1 / kling-2.0 / kling-1.6 (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            firstFrameUrl: First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls
            lastFrameUrl: Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            generateAudio: Whether to generate audio, default false (only kling-3.0-omni / kling-3.0 / kling-2.6; billed at the audio tier)
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "generateAudio": generateAudio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class KlingReferenceToVideo(TaskCapability):
    """Kling — Reference to Video.

    ``POST /api/octoway/generator/kling``
    """

    D = Descriptor(id="kling/reference-to-video", mode="async", method="POST", path="/api/octoway/generator/kling", query_path="/api/octoway/info/kling?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[Any]] = None, videoUrls: Optional[List[Any]] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, generateAudio: Optional[bool] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: kling-3.0-turbo / kling-3.0-omni / kling-3.0 / kling-o1 / kling-2.6 / kling-2.5-turbo / kling-2.1 / kling-2.0 / kling-1.6 (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            imageUrls: Reference image URL array (≤7, publicly reachable); send at least one of imageUrls / videoUrls
            videoUrls: Reference video URL (≤1; only kling-3.0-omni / kling-o1; billed at the "with reference video" tier and cannot be combined with audio)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio, e.g. 16:9 / 9:16 / 1:1
            generateAudio: Whether to generate audio, default false (only kling-3.0-omni / kling-3.0 / kling-2.6; billed at the audio tier)
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return self._submit(clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "videoUrls": videoUrls, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "generateAudio": generateAudio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options)

    def run(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[Any]] = None, videoUrls: Optional[List[Any]] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, generateAudio: Optional[bool] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: kling-3.0-turbo / kling-3.0-omni / kling-3.0 / kling-o1 / kling-2.6 / kling-2.5-turbo / kling-2.1 / kling-2.0 / kling-1.6 (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            imageUrls: Reference image URL array (≤7, publicly reachable); send at least one of imageUrls / videoUrls
            videoUrls: Reference video URL (≤1; only kling-3.0-omni / kling-o1; billed at the "with reference video" tier and cannot be combined with audio)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio, e.g. 16:9 / 9:16 / 1:1
            generateAudio: Whether to generate audio, default false (only kling-3.0-omni / kling-3.0 / kling-2.6; billed at the audio tier)
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "videoUrls": videoUrls, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "generateAudio": generateAudio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class KlingTextToVideo(TaskCapability):
    """Kling — Text to Video.

    ``POST /api/octoway/generator/kling``
    """

    D = Descriptor(id="kling/text-to-video", mode="async", method="POST", path="/api/octoway/generator/kling", query_path="/api/octoway/info/kling?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: str, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, generateAudio: Optional[bool] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: kling-3.0-turbo / kling-3.0-omni / kling-3.0 / kling-o1 / kling-2.6 / kling-2.5-turbo / kling-2.1 / kling-2.0 / kling-1.6 (see the sub-model table below)
            prompt: Video description (required for text-to-video)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio, e.g. 16:9 / 9:16 / 1:1
            generateAudio: Whether to generate audio, default false (only kling-3.0-omni / kling-3.0 / kling-2.6; billed at the audio tier)
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return self._submit(clean({"model": model, "prompt": prompt, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "generateAudio": generateAudio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options)

    def run(self, *, model: str, prompt: str, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, generateAudio: Optional[bool] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: kling-3.0-turbo / kling-3.0-omni / kling-3.0 / kling-o1 / kling-2.6 / kling-2.5-turbo / kling-2.1 / kling-2.0 / kling-1.6 (see the sub-model table below)
            prompt: Video description (required for text-to-video)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio, e.g. 16:9 / 9:16 / 1:1
            generateAudio: Whether to generate audio, default false (only kling-3.0-omni / kling-3.0 / kling-2.6; billed at the audio tier)
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "generateAudio": generateAudio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class LyriaMusic(TaskCapability):
    """Lyria Music — Generate Music.

    ``POST /api/octoway/generator/lyria``
    """

    D = Descriptor(id="lyria/music", mode="async", method="POST", path="/api/octoway/generator/lyria", query_path="/api/octoway/info/lyria?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: str, lyrics: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: lyria-3.0-clip / lyria-3.0-pro
            prompt: Style / mood / instruments (optional when lyrics is given)
            lyrics: Lyrics (optional); [verse] / [chorus] section tags supported
        """
        return self._submit(clean({"model": model, "prompt": prompt, "lyrics": lyrics}, extra), request_options)

    def run(self, *, model: str, prompt: str, lyrics: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: lyria-3.0-clip / lyria-3.0-pro
            prompt: Style / mood / instruments (optional when lyrics is given)
            lyrics: Lyrics (optional); [verse] / [chorus] section tags supported
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "lyrics": lyrics}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class MingmouImageTextToImage(TaskCapability):
    """Tencent Mingmou Image — Text to Image.

    ``POST /api/octoway/generator/mingmou``
    """

    D = Descriptor(id="mingmou-image/text-to-image", mode="async", method="POST", path="/api/octoway/generator/mingmou", query_path="/api/octoway/info/mingmou?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: str, aspectRatio: Optional[str] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: mingmou-image-1.0
            prompt: Image description
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return self._submit(clean({"model": model, "prompt": prompt, "aspectRatio": aspectRatio, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options)

    def run(self, *, model: str, prompt: str, aspectRatio: Optional[str] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: mingmou-image-1.0
            prompt: Image description
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "aspectRatio": aspectRatio, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class MingmouImageToVideo(TaskCapability):
    """Tencent Mingmou — Image / First-Last Frame Video.

    ``POST /api/octoway/generator/mingmou``
    """

    D = Descriptor(id="mingmou/image-to-video", mode="async", method="POST", path="/api/octoway/generator/mingmou", query_path="/api/octoway/info/mingmou?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: Optional[str] = None, firstFrameUrl: str, lastFrameUrl: Optional[str] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: mingmou-1.0 (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            firstFrameUrl: First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls
            lastFrameUrl: Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return self._submit(clean({"model": model, "prompt": prompt, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options)

    def run(self, *, model: str, prompt: Optional[str] = None, firstFrameUrl: str, lastFrameUrl: Optional[str] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: mingmou-1.0 (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            firstFrameUrl: First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls
            lastFrameUrl: Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class MingmouTextToVideo(TaskCapability):
    """Tencent Mingmou — Text to Video.

    ``POST /api/octoway/generator/mingmou``
    """

    D = Descriptor(id="mingmou/text-to-video", mode="async", method="POST", path="/api/octoway/generator/mingmou", query_path="/api/octoway/info/mingmou?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: str, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: mingmou-1.0 (see the sub-model table below)
            prompt: Video description (required for text-to-video)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio, e.g. 16:9 / 9:16 / 1:1
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return self._submit(clean({"model": model, "prompt": prompt, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options)

    def run(self, *, model: str, prompt: str, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: mingmou-1.0 (see the sub-model table below)
            prompt: Video description (required for text-to-video)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio, e.g. 16:9 / 9:16 / 1:1
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class MinimaxMusicMusic(TaskCapability):
    """MiniMax Music — Generate Music.

    ``POST /api/octoway/generator/minimax-music``
    """

    D = Descriptor(id="minimax-music/music", mode="async", method="POST", path="/api/octoway/generator/minimax-music", query_path="/api/octoway/info/minimax-music?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: str, lyrics: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: minimax-music-3.0 / minimax-music-2.6 / minimax-music-2.5 / minimax-music-2.0
            prompt: Style / mood / instruments (optional when lyrics is given)
            lyrics: Lyrics (optional); [verse] / [chorus] section tags supported
        """
        return self._submit(clean({"model": model, "prompt": prompt, "lyrics": lyrics}, extra), request_options)

    def run(self, *, model: str, prompt: str, lyrics: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: minimax-music-3.0 / minimax-music-2.6 / minimax-music-2.5 / minimax-music-2.0
            prompt: Style / mood / instruments (optional when lyrics is given)
            lyrics: Lyrics (optional); [verse] / [chorus] section tags supported
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "lyrics": lyrics}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class MinimaxCf(TaskCapability):
    """MiniMax — CF Super-res.

    ``POST /v1/videos``
    """

    D = Descriptor(id="minimax/cf", mode="raw-async", method="POST", path="/v1/videos", query_path="/v1/videos/{id}", content_type="application/json")

    def submit(self, *, model: Optional[str] = None, workflow_id: str, prompt: str, image_urls: Optional[List[str]] = None, first_image: Optional[str] = None, last_image: Optional[str] = None, ratio: Optional[str] = None, resolution: Optional[str] = None, duration: Optional[int] = None, reference_videos: Optional[List[str]] = None, audio_urls: Optional[List[str]] = None, prompt_enhance: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Fixed minimax-h3
            workflow_id: Workflow; 1 of 3 on this page: cf-multi-reference / cf-mj / cf-fl2v. See the table below for what each does; none of these can be inferred from inputs — you must set it explicitly
            prompt: Required. Text description (the new engine always requires prompt — including image-to-video and first/last-frame, e.g. "gentle camera push-in, soft light")
            image_urls: Reference image URLs, up to 9 (alias: images). Only for cf-multi-reference / cf-mj, where it is required; not accepted by cf-fl2v
            first_image: First-frame keyframe image URL (alias: first_frame_image). Only for cf-fl2v, where it is required
            last_image: Last-frame keyframe image URL (optional, alias: last_frame_image). Only for cf-fl2v; must accompany first_image — passing last only returns invalid_request
            ratio: Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (ratio x resolution tier determine the output size; see the size table)
            resolution: Resolution tier (CF super-res workflow): 2K / 4K, default 2K (480P/768P/1080P not accepted); priced above the standard tiers — see the pricing page
            duration: Duration (sec) integer 4-15, default 4 (alias: seconds); cf-fl2v caps at 10 seconds
            reference_videos: Reference video URLs, up to 3, as motion/style reference (alias: reference_video). Only for cf-multi-reference / cf-mj
            audio_urls: Audio URLs, up to 3, for audio-guided generation (alias: reference_audios). Only for cf-multi-reference / cf-mj
            prompt_enhance: Prompt enhancement (optional, boolean); defaults to on if omitted
        """
        return self._submit(clean({"model": model, "workflow_id": workflow_id, "prompt": prompt, "image_urls": image_urls, "first_image": first_image, "last_image": last_image, "ratio": ratio, "resolution": resolution, "duration": duration, "reference_videos": reference_videos, "audio_urls": audio_urls, "prompt_enhance": prompt_enhance}, extra), request_options)

    def run(self, *, model: Optional[str] = None, workflow_id: str, prompt: str, image_urls: Optional[List[str]] = None, first_image: Optional[str] = None, last_image: Optional[str] = None, ratio: Optional[str] = None, resolution: Optional[str] = None, duration: Optional[int] = None, reference_videos: Optional[List[str]] = None, audio_urls: Optional[List[str]] = None, prompt_enhance: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Fixed minimax-h3
            workflow_id: Workflow; 1 of 3 on this page: cf-multi-reference / cf-mj / cf-fl2v. See the table below for what each does; none of these can be inferred from inputs — you must set it explicitly
            prompt: Required. Text description (the new engine always requires prompt — including image-to-video and first/last-frame, e.g. "gentle camera push-in, soft light")
            image_urls: Reference image URLs, up to 9 (alias: images). Only for cf-multi-reference / cf-mj, where it is required; not accepted by cf-fl2v
            first_image: First-frame keyframe image URL (alias: first_frame_image). Only for cf-fl2v, where it is required
            last_image: Last-frame keyframe image URL (optional, alias: last_frame_image). Only for cf-fl2v; must accompany first_image — passing last only returns invalid_request
            ratio: Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (ratio x resolution tier determine the output size; see the size table)
            resolution: Resolution tier (CF super-res workflow): 2K / 4K, default 2K (480P/768P/1080P not accepted); priced above the standard tiers — see the pricing page
            duration: Duration (sec) integer 4-15, default 4 (alias: seconds); cf-fl2v caps at 10 seconds
            reference_videos: Reference video URLs, up to 3, as motion/style reference (alias: reference_video). Only for cf-multi-reference / cf-mj
            audio_urls: Audio URLs, up to 3, for audio-guided generation (alias: reference_audios). Only for cf-multi-reference / cf-mj
            prompt_enhance: Prompt enhancement (optional, boolean); defaults to on if omitted
        """
        return self._run(
            clean({"model": model, "workflow_id": workflow_id, "prompt": prompt, "image_urls": image_urls, "first_image": first_image, "last_image": last_image, "ratio": ratio, "resolution": resolution, "duration": duration, "reference_videos": reference_videos, "audio_urls": audio_urls, "prompt_enhance": prompt_enhance}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class MinimaxFl2v(TaskCapability):
    """MiniMax — First/Last Frame Video.

    ``POST /v1/videos``
    """

    D = Descriptor(id="minimax/fl2v", mode="raw-async", method="POST", path="/v1/videos", query_path="/v1/videos/{id}", content_type="application/json")

    def submit(self, *, model: Optional[str] = None, workflow_id: Optional[str] = None, prompt: str, first_image: str, last_image: Optional[str] = None, ratio: Optional[str] = None, resolution: Optional[str] = None, duration: Optional[int] = None, prompt_enhance: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Fixed minimax-h3
            workflow_id: Workflow; this page uses fl2v (omit to infer from inputs: first_image->fl2v, image_urls->multi-reference, none->text-to-video; CF super-res / 4-image / flexible-multi-ref / MJ cannot be inferred and must be set explicitly)
            prompt: Required. Text description (the new engine always requires prompt — including image-to-video and first/last-frame, e.g. "gentle camera push-in, soft light")
            first_image: First-frame keyframe image URL (required, alias: first_frame_image); first-only pins the opening frame, the model free-runs the ending
            last_image: Last-frame keyframe image URL (optional, alias: last_frame_image); must accompany first_image — passing last only returns invalid_request
            ratio: Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (ratio x resolution tier determine the output size; see the size table)
            resolution: Resolution tier (case-insensitive): 480P / 768P / 1080P, default 1080P; the unit price varies by tier — see the pricing page
            duration: Duration (sec) integer 4~10, default 4 (alias: seconds)
            prompt_enhance: Prompt enhancement (optional, boolean); defaults to on if omitted
        """
        return self._submit(clean({"model": model, "workflow_id": workflow_id, "prompt": prompt, "first_image": first_image, "last_image": last_image, "ratio": ratio, "resolution": resolution, "duration": duration, "prompt_enhance": prompt_enhance}, extra), request_options)

    def run(self, *, model: Optional[str] = None, workflow_id: Optional[str] = None, prompt: str, first_image: str, last_image: Optional[str] = None, ratio: Optional[str] = None, resolution: Optional[str] = None, duration: Optional[int] = None, prompt_enhance: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Fixed minimax-h3
            workflow_id: Workflow; this page uses fl2v (omit to infer from inputs: first_image->fl2v, image_urls->multi-reference, none->text-to-video; CF super-res / 4-image / flexible-multi-ref / MJ cannot be inferred and must be set explicitly)
            prompt: Required. Text description (the new engine always requires prompt — including image-to-video and first/last-frame, e.g. "gentle camera push-in, soft light")
            first_image: First-frame keyframe image URL (required, alias: first_frame_image); first-only pins the opening frame, the model free-runs the ending
            last_image: Last-frame keyframe image URL (optional, alias: last_frame_image); must accompany first_image — passing last only returns invalid_request
            ratio: Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (ratio x resolution tier determine the output size; see the size table)
            resolution: Resolution tier (case-insensitive): 480P / 768P / 1080P, default 1080P; the unit price varies by tier — see the pricing page
            duration: Duration (sec) integer 4~10, default 4 (alias: seconds)
            prompt_enhance: Prompt enhancement (optional, boolean); defaults to on if omitted
        """
        return self._run(
            clean({"model": model, "workflow_id": workflow_id, "prompt": prompt, "first_image": first_image, "last_image": last_image, "ratio": ratio, "resolution": resolution, "duration": duration, "prompt_enhance": prompt_enhance}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class MinimaxLhMultiReference(TaskCapability):
    """MiniMax — Flexible Multi-reference.

    ``POST /v1/videos``
    """

    D = Descriptor(id="minimax/lh-multi-reference", mode="raw-async", method="POST", path="/v1/videos", query_path="/v1/videos/{id}", content_type="application/json")

    def submit(self, *, model: Optional[str] = None, workflow_id: Optional[str] = None, prompt: str, image_urls: List[str], ratio: Optional[str] = None, resolution: Optional[str] = None, duration: Optional[int] = None, prompt_enhance: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Fixed minimax-h3
            workflow_id: Workflow; this page uses lh-multi-reference (omit to infer from inputs: first_image->fl2v, image_urls->multi-reference, none->text-to-video; CF super-res / 4-image / flexible-multi-ref / MJ cannot be inferred and must be set explicitly)
            prompt: Required. Text description (the new engine always requires prompt — including image-to-video and first/last-frame, e.g. "gentle camera push-in, soft light")
            image_urls: Reference image URLs, up to 4 (alias: images)
            ratio: Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (ratio x resolution tier determine the output size; see the size table)
            resolution: Resolution tier (case-insensitive): 480P / 768P, default 768P; the unit price varies by tier — see the pricing page
            duration: Duration (sec) integer 4~10, default 4 (alias: seconds)
            prompt_enhance: Prompt enhancement (optional, boolean); defaults to on if omitted
        """
        return self._submit(clean({"model": model, "workflow_id": workflow_id, "prompt": prompt, "image_urls": image_urls, "ratio": ratio, "resolution": resolution, "duration": duration, "prompt_enhance": prompt_enhance}, extra), request_options)

    def run(self, *, model: Optional[str] = None, workflow_id: Optional[str] = None, prompt: str, image_urls: List[str], ratio: Optional[str] = None, resolution: Optional[str] = None, duration: Optional[int] = None, prompt_enhance: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Fixed minimax-h3
            workflow_id: Workflow; this page uses lh-multi-reference (omit to infer from inputs: first_image->fl2v, image_urls->multi-reference, none->text-to-video; CF super-res / 4-image / flexible-multi-ref / MJ cannot be inferred and must be set explicitly)
            prompt: Required. Text description (the new engine always requires prompt — including image-to-video and first/last-frame, e.g. "gentle camera push-in, soft light")
            image_urls: Reference image URLs, up to 4 (alias: images)
            ratio: Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (ratio x resolution tier determine the output size; see the size table)
            resolution: Resolution tier (case-insensitive): 480P / 768P, default 768P; the unit price varies by tier — see the pricing page
            duration: Duration (sec) integer 4~10, default 4 (alias: seconds)
            prompt_enhance: Prompt enhancement (optional, boolean); defaults to on if omitted
        """
        return self._run(
            clean({"model": model, "workflow_id": workflow_id, "prompt": prompt, "image_urls": image_urls, "ratio": ratio, "resolution": resolution, "duration": duration, "prompt_enhance": prompt_enhance}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class MinimaxMultiReference(TaskCapability):
    """MiniMax — Multi-image Reference.

    ``POST /v1/videos``
    """

    D = Descriptor(id="minimax/multi-reference", mode="raw-async", method="POST", path="/v1/videos", query_path="/v1/videos/{id}", content_type="application/json")

    def submit(self, *, model: Optional[str] = None, workflow_id: Optional[str] = None, prompt: str, image_urls: List[str], ratio: Optional[str] = None, resolution: Optional[str] = None, duration: Optional[int] = None, reference_videos: Optional[List[str]] = None, audio_urls: Optional[List[str]] = None, prompt_enhance: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Fixed minimax-h3
            workflow_id: Workflow; 1 of 3 on this page: multi-reference / multi-reference-4 / mj. See the table below for what each does; omit it and inputs are inferred as multi-reference; the other values must be set explicitly
            prompt: Required. Text description (the new engine always requires prompt — including image-to-video and first/last-frame, e.g. "gentle camera push-in, soft light")
            image_urls: Reference image URLs, up to 9 (alias: images)
            ratio: Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (ratio x resolution tier determine the output size; see the size table)
            resolution: Resolution tier (case-insensitive): 480P / 768P / 1080P, default 1080P; the unit price varies by tier — see the pricing page
            duration: Duration (sec) integer 4~15, default 4 (alias: seconds)
            reference_videos: Reference video URLs, up to 3, as motion/style reference (aliases: reference_video (single) / video_urls / videos)
            audio_urls: Audio URLs, up to 3, for audio-guided generation (alias: reference_audios)
            prompt_enhance: Prompt enhancement (optional, boolean); defaults to on if omitted
        """
        return self._submit(clean({"model": model, "workflow_id": workflow_id, "prompt": prompt, "image_urls": image_urls, "ratio": ratio, "resolution": resolution, "duration": duration, "reference_videos": reference_videos, "audio_urls": audio_urls, "prompt_enhance": prompt_enhance}, extra), request_options)

    def run(self, *, model: Optional[str] = None, workflow_id: Optional[str] = None, prompt: str, image_urls: List[str], ratio: Optional[str] = None, resolution: Optional[str] = None, duration: Optional[int] = None, reference_videos: Optional[List[str]] = None, audio_urls: Optional[List[str]] = None, prompt_enhance: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Fixed minimax-h3
            workflow_id: Workflow; 1 of 3 on this page: multi-reference / multi-reference-4 / mj. See the table below for what each does; omit it and inputs are inferred as multi-reference; the other values must be set explicitly
            prompt: Required. Text description (the new engine always requires prompt — including image-to-video and first/last-frame, e.g. "gentle camera push-in, soft light")
            image_urls: Reference image URLs, up to 9 (alias: images)
            ratio: Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (ratio x resolution tier determine the output size; see the size table)
            resolution: Resolution tier (case-insensitive): 480P / 768P / 1080P, default 1080P; the unit price varies by tier — see the pricing page
            duration: Duration (sec) integer 4~15, default 4 (alias: seconds)
            reference_videos: Reference video URLs, up to 3, as motion/style reference (aliases: reference_video (single) / video_urls / videos)
            audio_urls: Audio URLs, up to 3, for audio-guided generation (alias: reference_audios)
            prompt_enhance: Prompt enhancement (optional, boolean); defaults to on if omitted
        """
        return self._run(
            clean({"model": model, "workflow_id": workflow_id, "prompt": prompt, "image_urls": image_urls, "ratio": ratio, "resolution": resolution, "duration": duration, "reference_videos": reference_videos, "audio_urls": audio_urls, "prompt_enhance": prompt_enhance}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class MinimaxTextToVideo(TaskCapability):
    """MiniMax — Text to Video.

    ``POST /v1/videos``
    """

    D = Descriptor(id="minimax/text-to-video", mode="raw-async", method="POST", path="/v1/videos", query_path="/v1/videos/{id}", content_type="application/json")

    def submit(self, *, model: Optional[str] = None, workflow_id: Optional[str] = None, prompt: str, ratio: Optional[str] = None, resolution: Optional[str] = None, duration: Optional[int] = None, prompt_enhance: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Fixed minimax-h3
            workflow_id: Workflow; this page uses text-to-video (omit to infer from inputs: first_image->fl2v, image_urls->multi-reference, none->text-to-video; CF super-res / 4-image / flexible-multi-ref / MJ cannot be inferred and must be set explicitly)
            prompt: Required. Text description (the new engine always requires prompt — including image-to-video and first/last-frame, e.g. "gentle camera push-in, soft light")
            ratio: Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (ratio x resolution tier determine the output size; see the size table)
            resolution: Resolution tier (case-insensitive): 480P / 768P / 1080P, default 1080P; the unit price varies by tier — see the pricing page
            duration: Duration (sec) integer 4~15, default 4 (alias: seconds)
            prompt_enhance: Prompt enhancement (optional, boolean); defaults to on if omitted
        """
        return self._submit(clean({"model": model, "workflow_id": workflow_id, "prompt": prompt, "ratio": ratio, "resolution": resolution, "duration": duration, "prompt_enhance": prompt_enhance}, extra), request_options)

    def run(self, *, model: Optional[str] = None, workflow_id: Optional[str] = None, prompt: str, ratio: Optional[str] = None, resolution: Optional[str] = None, duration: Optional[int] = None, prompt_enhance: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Fixed minimax-h3
            workflow_id: Workflow; this page uses text-to-video (omit to infer from inputs: first_image->fl2v, image_urls->multi-reference, none->text-to-video; CF super-res / 4-image / flexible-multi-ref / MJ cannot be inferred and must be set explicitly)
            prompt: Required. Text description (the new engine always requires prompt — including image-to-video and first/last-frame, e.g. "gentle camera push-in, soft light")
            ratio: Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (ratio x resolution tier determine the output size; see the size table)
            resolution: Resolution tier (case-insensitive): 480P / 768P / 1080P, default 1080P; the unit price varies by tier — see the pricing page
            duration: Duration (sec) integer 4~15, default 4 (alias: seconds)
            prompt_enhance: Prompt enhancement (optional, boolean); defaults to on if omitted
        """
        return self._run(
            clean({"model": model, "workflow_id": workflow_id, "prompt": prompt, "ratio": ratio, "resolution": resolution, "duration": duration, "prompt_enhance": prompt_enhance}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class MjTextToImage(TaskCapability):
    """Midjourney — Text to Image.

    ``POST /api/octoway/generator/mj``
    """

    D = Descriptor(id="mj/text-to-image", mode="async", method="POST", path="/api/octoway/generator/mj", query_path="/api/octoway/info/mj?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: str, aspectRatio: Optional[str] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: mj-v8.2 / mj-v8.1 / mj-v7 / mj-niji7
            prompt: Image description
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return self._submit(clean({"model": model, "prompt": prompt, "aspectRatio": aspectRatio, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options)

    def run(self, *, model: str, prompt: str, aspectRatio: Optional[str] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: mj-v8.2 / mj-v8.1 / mj-v7 / mj-niji7
            prompt: Image description
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "aspectRatio": aspectRatio, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class MurekaMusic(TaskCapability):
    """Mureka Music — Generate Music.

    ``POST /api/octoway/generator/mureka``
    """

    D = Descriptor(id="mureka/music", mode="async", method="POST", path="/api/octoway/generator/mureka", query_path="/api/octoway/info/mureka?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: str, lyrics: str, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: mureka-song-9 / mureka-song-8
            prompt: Style / mood / instruments (optional when lyrics is given)
            lyrics: Lyrics (required; generation fails without lyrics); [verse] / [chorus] section tags supported
        """
        return self._submit(clean({"model": model, "prompt": prompt, "lyrics": lyrics}, extra), request_options)

    def run(self, *, model: str, prompt: str, lyrics: str, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: mureka-song-9 / mureka-song-8
            prompt: Style / mood / instruments (optional when lyrics is given)
            lyrics: Lyrics (required; generation fails without lyrics); [verse] / [chorus] section tags supported
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "lyrics": lyrics}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class NanoImageToImage(TaskCapability):
    """Nano Banana — Image to Image.

    ``POST /api/octoway/generator/nano``
    """

    D = Descriptor(id="nano/image-to-image", mode="async", method="POST", path="/api/octoway/generator/nano", query_path="/api/octoway/info/nano?id={id}", content_type="application/json")

    def submit(self, *, model: Optional[str] = None, prompt: str, filesUrl: List[str], numImages: Optional[int] = None, aspectRatio: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Same as above
            prompt: Image description
            filesUrl: Reference image URL(s)
            numImages: Number of images 1-4
            aspectRatio: Output ratio
        """
        return self._submit(clean({"model": model, "prompt": prompt, "filesUrl": filesUrl, "numImages": numImages, "aspectRatio": aspectRatio}, extra), request_options)

    def run(self, *, model: Optional[str] = None, prompt: str, filesUrl: List[str], numImages: Optional[int] = None, aspectRatio: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Same as above
            prompt: Image description
            filesUrl: Reference image URL(s)
            numImages: Number of images 1-4
            aspectRatio: Output ratio
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "filesUrl": filesUrl, "numImages": numImages, "aspectRatio": aspectRatio}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class NanoSyncCall(DirectCapability):
    """Nano Banana — Synchronous call (Gemini protocol).

    ``POST /v1beta/models/{model}:generateContent``
    """

    D = Descriptor(id="nano/sync-call", mode="sync", method="POST", path="/v1beta/models/{model}:generateContent", content_type="application/json", path_vars=("model",))

    def run(self, *, model: str, contents: List[Any], generationConfig: Dict[str, Any], request_options: Optional[RequestOptions] = None, **extra: Any) -> Any:
        """Send the request and return the result directly (no polling).

        Args:
            model: Model id in the URL path (tier mapping): gemini-2.5-flash-image (Nano, 1K) / gemini-3-pro-image-preview (Nano Pro, 1K/2K/4K) / gemini-3.1-flash-image-preview (Nano 2, 1K/2K/4K)
            contents: Native Gemini contents array; each item has role and parts[]. Text-to-image usually needs a single role="user" item.
            generationConfig: Generation config object; see the sub-fields below
        """
        return self._run(clean({"model": model, "contents": contents, "generationConfig": generationConfig}, extra), request_options)


class NanoSyncCallMultipart(DirectCapability):
    """Nano Banana — multipart form upload (text-to-image / image-to-image).

    ``POST /v1beta/models/{model}:generateContent``
    """

    D = Descriptor(id="nano/sync-call#multipart", mode="sync", method="POST", path="/v1beta/models/{model}:generateContent", content_type="multipart/form-data", path_vars=("model",), file_fields=("image",))

    def run(self, *, model: str, prompt: str, image: Optional[Uploadable] = None, n: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Any:
        """Send the request and return the result directly (no polling).

        Args:
            model: Model id in the URL path (tier mapping): gemini-2.5-flash-image (Nano, 1K) / gemini-3-pro-image-preview (Nano Pro, 1K/2K/4K) / gemini-3.1-flash-image-preview (Nano 2). model comes from the URL path only, never a form field.
            prompt: Text prompt: describes the image for text-to-image, or the edit instruction for image-to-image
            image: Reference image file (for image-to-image). Repeat the field for up to 4 images: -F image=@a.png -F image=@b.png; omit for text-to-image. png / jpg / webp
            n: Number of images, max 4 (maps to generationConfig.candidateCount), default 1; charged per image (xN) and settled by the number of successful images
        """
        return self._run(clean({"model": model, "prompt": prompt, "image": image, "n": n}, extra), request_options)


class NanoTextToImage(TaskCapability):
    """Nano Banana — Text to Image.

    ``POST /api/octoway/generator/nano``
    """

    D = Descriptor(id="nano/text-to-image", mode="async", method="POST", path="/api/octoway/generator/nano", query_path="/api/octoway/info/nano?id={id}", content_type="application/json")

    def submit(self, *, model: Optional[str] = None, prompt: str, numImages: Optional[int] = None, aspectRatio: Optional[str] = None, resolution: Optional[str] = None, outputFormat: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: nano-banana / -pro / -2 / -2.1, default nano-banana
            prompt: Image description
            numImages: Number of images 1-4, default 1
            aspectRatio: Output ratio (banana/pro: 21:9 1:1 4:3 3:2 2:3 5:4 4:5 3:4 16:9 9:16 auto; nano-banana-2 / nano-banana-2.1 also 1:4 1:8 4:1 8:1, and on nano-banana-2.1 those four are 1K only)
            resolution: Resolution: 1K / 2K / 4K, default 1K (nano-banana standard is 1K only; nano-banana-pro / nano-banana-2 / nano-banana-2.1 support 2K/4K)
            outputFormat: Output format (optional)
        """
        return self._submit(clean({"model": model, "prompt": prompt, "numImages": numImages, "aspectRatio": aspectRatio, "resolution": resolution, "outputFormat": outputFormat}, extra), request_options)

    def run(self, *, model: Optional[str] = None, prompt: str, numImages: Optional[int] = None, aspectRatio: Optional[str] = None, resolution: Optional[str] = None, outputFormat: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: nano-banana / -pro / -2 / -2.1, default nano-banana
            prompt: Image description
            numImages: Number of images 1-4, default 1
            aspectRatio: Output ratio (banana/pro: 21:9 1:1 4:3 3:2 2:3 5:4 4:5 3:4 16:9 9:16 auto; nano-banana-2 / nano-banana-2.1 also 1:4 1:8 4:1 8:1, and on nano-banana-2.1 those four are 1K only)
            resolution: Resolution: 1K / 2K / 4K, default 1K (nano-banana standard is 1K only; nano-banana-pro / nano-banana-2 / nano-banana-2.1 support 2K/4K)
            outputFormat: Output format (optional)
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "numImages": numImages, "aspectRatio": aspectRatio, "resolution": resolution, "outputFormat": outputFormat}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class PixverseImageToVideo(TaskCapability):
    """PixVerse — Image / First-Last Frame Video.

    ``POST /api/octoway/generator/pixverse``
    """

    D = Descriptor(id="pixverse/image-to-video", mode="async", method="POST", path="/api/octoway/generator/pixverse", query_path="/api/octoway/info/pixverse?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: Optional[str] = None, firstFrameUrl: str, lastFrameUrl: Optional[str] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, generateAudio: Optional[bool] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: pixverse-v5.6 / pixverse-v6 / pixverse-c1 (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            firstFrameUrl: First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls
            lastFrameUrl: Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            generateAudio: Whether to generate audio, default false (only pixverse-v6 / pixverse-c1; billed at the audio tier)
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return self._submit(clean({"model": model, "prompt": prompt, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "generateAudio": generateAudio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options)

    def run(self, *, model: str, prompt: Optional[str] = None, firstFrameUrl: str, lastFrameUrl: Optional[str] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, generateAudio: Optional[bool] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: pixverse-v5.6 / pixverse-v6 / pixverse-c1 (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            firstFrameUrl: First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls
            lastFrameUrl: Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            generateAudio: Whether to generate audio, default false (only pixverse-v6 / pixverse-c1; billed at the audio tier)
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "generateAudio": generateAudio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class PixverseTextToVideo(TaskCapability):
    """PixVerse — Text to Video.

    ``POST /api/octoway/generator/pixverse``
    """

    D = Descriptor(id="pixverse/text-to-video", mode="async", method="POST", path="/api/octoway/generator/pixverse", query_path="/api/octoway/info/pixverse?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: str, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, generateAudio: Optional[bool] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: pixverse-v5.6 / pixverse-v6 / pixverse-c1 (see the sub-model table below)
            prompt: Video description (required for text-to-video)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio, e.g. 16:9 / 9:16 / 1:1
            generateAudio: Whether to generate audio, default false (only pixverse-v6 / pixverse-c1; billed at the audio tier)
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return self._submit(clean({"model": model, "prompt": prompt, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "generateAudio": generateAudio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options)

    def run(self, *, model: str, prompt: str, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, generateAudio: Optional[bool] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: pixverse-v5.6 / pixverse-v6 / pixverse-c1 (see the sub-model table below)
            prompt: Video description (required for text-to-video)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio, e.g. 16:9 / 9:16 / 1:1
            generateAudio: Whether to generate audio, default false (only pixverse-v6 / pixverse-c1; billed at the audio tier)
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "generateAudio": generateAudio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class QwenAsrFastRecognition(TaskCapability):
    """Qwen ASR — Fast Recognition (Text).

    ``POST /api/octoway/generator/qwen``
    """

    D = Descriptor(id="qwen-asr/fast-recognition", mode="async", method="POST", path="/api/octoway/generator/qwen", query_path="/api/octoway/info/qwen?id={id}", content_type="application/json")

    def submit(self, *, model: str, audioUrl: str, duration: int, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: qwen3-asr-flash
            audioUrl: Input audio file URL (replaces prompt; ASR has no prompt).
            duration: ⚠️ Input audio duration in seconds — drives billing. Default 5; always pass the real length or billing is badly underestimated.
            webhookUrl: Completion webhook URL (optional).
        """
        return self._submit(clean({"model": model, "audioUrl": audioUrl, "duration": duration, "webhookUrl": webhookUrl}, extra), request_options)

    def run(self, *, model: str, audioUrl: str, duration: int, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: qwen3-asr-flash
            audioUrl: Input audio file URL (replaces prompt; ASR has no prompt).
            duration: ⚠️ Input audio duration in seconds — drives billing. Default 5; always pass the real length or billing is badly underestimated.
            webhookUrl: Completion webhook URL (optional).
        """
        return self._run(
            clean({"model": model, "audioUrl": audioUrl, "duration": duration, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class QwenAsrFileTranscription(TaskCapability):
    """Qwen ASR — File Transcription.

    ``POST /api/octoway/generator/qwen``
    """

    D = Descriptor(id="qwen-asr/file-transcription", mode="async", method="POST", path="/api/octoway/generator/qwen", query_path="/api/octoway/info/qwen?id={id}", content_type="application/json")

    def submit(self, *, model: str, audioUrl: str, duration: int, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: fun-asr / fun-asr-mtl (multilingual) / qwen3-asr-flash-filetrans
            audioUrl: Input audio file URL (replaces prompt; ASR has no prompt).
            duration: ⚠️ Input audio duration in seconds — drives billing. Default 5; always pass the real length or billing is badly underestimated.
            webhookUrl: Completion webhook URL (optional).
        """
        return self._submit(clean({"model": model, "audioUrl": audioUrl, "duration": duration, "webhookUrl": webhookUrl}, extra), request_options)

    def run(self, *, model: str, audioUrl: str, duration: int, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: fun-asr / fun-asr-mtl (multilingual) / qwen3-asr-flash-filetrans
            audioUrl: Input audio file URL (replaces prompt; ASR has no prompt).
            duration: ⚠️ Input audio duration in seconds — drives billing. Default 5; always pass the real length or billing is badly underestimated.
            webhookUrl: Completion webhook URL (optional).
        """
        return self._run(
            clean({"model": model, "audioUrl": audioUrl, "duration": duration, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class QwenVideoImageToVideo(TaskCapability):
    """Qwen Video — Image to Video.

    ``POST /api/octoway/generator/qwen``
    """

    D = Descriptor(id="qwen-video/image-to-video", mode="async", method="POST", path="/api/octoway/generator/qwen", query_path="/api/octoway/info/qwen?id={id}", content_type="application/json")

    def submit(self, *, model: str, imageUrls: List[str], lastFrameUrl: Optional[str] = None, prompt: Optional[str] = None, duration: Optional[int] = None, aspectRatio: Optional[str] = None, audio: Optional[bool] = None, audioUrl: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: wan2.7-i2v / wan2.5-i2v-preview (audio on by default) / happyhorse-1.0-i2v / happyhorse-1.1-i2v / wan3.0-video / wan3.0-video-prime (all-in-one: pass imageUrls for image-to-video, lastFrameUrl for keyframes) / vidu/viduq3-pro_img2video (account not enabled, currently unavailable)
            imageUrls: Input image URL(s), usually first image is used as the first frame. Note: jpg / png only, no webp. For wan2.7-i2v continuation the first item may be a .mp4/.mov clip.
            lastFrameUrl: Last frame URL (wan2.7-i2v first+last frame / continuation end frame)
            prompt: Motion / camera prompt
            duration: Duration in seconds, default 5, affects billing; wan2.5-preview only 5 / 10; happyhorse 3-15; wan3.0-video/prime 2-30 (pass -1 for smart duration)
            aspectRatio: Ratio / resolution mapping: 16:9 and 9:16 usually map to 1080P; 1:1 maps to 720P; 4:3/3:4 map to 480P
            audio: Generate video with audio when supported
            audioUrl: Optional audio URL
            webhookUrl: Completion webhook URL
        """
        return self._submit(clean({"model": model, "imageUrls": imageUrls, "lastFrameUrl": lastFrameUrl, "prompt": prompt, "duration": duration, "aspectRatio": aspectRatio, "audio": audio, "audioUrl": audioUrl, "webhookUrl": webhookUrl}, extra), request_options)

    def run(self, *, model: str, imageUrls: List[str], lastFrameUrl: Optional[str] = None, prompt: Optional[str] = None, duration: Optional[int] = None, aspectRatio: Optional[str] = None, audio: Optional[bool] = None, audioUrl: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: wan2.7-i2v / wan2.5-i2v-preview (audio on by default) / happyhorse-1.0-i2v / happyhorse-1.1-i2v / wan3.0-video / wan3.0-video-prime (all-in-one: pass imageUrls for image-to-video, lastFrameUrl for keyframes) / vidu/viduq3-pro_img2video (account not enabled, currently unavailable)
            imageUrls: Input image URL(s), usually first image is used as the first frame. Note: jpg / png only, no webp. For wan2.7-i2v continuation the first item may be a .mp4/.mov clip.
            lastFrameUrl: Last frame URL (wan2.7-i2v first+last frame / continuation end frame)
            prompt: Motion / camera prompt
            duration: Duration in seconds, default 5, affects billing; wan2.5-preview only 5 / 10; happyhorse 3-15; wan3.0-video/prime 2-30 (pass -1 for smart duration)
            aspectRatio: Ratio / resolution mapping: 16:9 and 9:16 usually map to 1080P; 1:1 maps to 720P; 4:3/3:4 map to 480P
            audio: Generate video with audio when supported
            audioUrl: Optional audio URL
            webhookUrl: Completion webhook URL
        """
        return self._run(
            clean({"model": model, "imageUrls": imageUrls, "lastFrameUrl": lastFrameUrl, "prompt": prompt, "duration": duration, "aspectRatio": aspectRatio, "audio": audio, "audioUrl": audioUrl, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class QwenVideoReferenceToVideo(TaskCapability):
    """Qwen Video — Reference to Video.

    ``POST /api/octoway/generator/qwen``
    """

    D = Descriptor(id="qwen-video/reference-to-video", mode="async", method="POST", path="/api/octoway/generator/qwen", query_path="/api/octoway/info/qwen?id={id}", content_type="application/json")

    def submit(self, *, model: str, imageUrls: List[str], prompt: Optional[str] = None, duration: Optional[int] = None, aspectRatio: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: wan2.7-r2v / happyhorse-1.0-r2v / happyhorse-1.1-r2v / wan3.0-video / wan3.0-video-prime (all-in-one: pass reference imageUrls for reference-to-video)
            imageUrls: Reference image URL(s). Note: jpg / png only, no webp. happyhorse accepts 1-9 images; reference the Nth with [Image N] in the prompt
            prompt: Video prompt / guidance instruction
            duration: Duration in seconds, default 5, affects billing; happyhorse 3-15; wan3.0-video/prime 2-30 (pass -1 for smart duration)
            aspectRatio: Ratio / resolution mapping; happyhorse also supports 4:5 / 5:4 / 9:21 / 21:9
            webhookUrl: Completion webhook URL
        """
        return self._submit(clean({"model": model, "imageUrls": imageUrls, "prompt": prompt, "duration": duration, "aspectRatio": aspectRatio, "webhookUrl": webhookUrl}, extra), request_options)

    def run(self, *, model: str, imageUrls: List[str], prompt: Optional[str] = None, duration: Optional[int] = None, aspectRatio: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: wan2.7-r2v / happyhorse-1.0-r2v / happyhorse-1.1-r2v / wan3.0-video / wan3.0-video-prime (all-in-one: pass reference imageUrls for reference-to-video)
            imageUrls: Reference image URL(s). Note: jpg / png only, no webp. happyhorse accepts 1-9 images; reference the Nth with [Image N] in the prompt
            prompt: Video prompt / guidance instruction
            duration: Duration in seconds, default 5, affects billing; happyhorse 3-15; wan3.0-video/prime 2-30 (pass -1 for smart duration)
            aspectRatio: Ratio / resolution mapping; happyhorse also supports 4:5 / 5:4 / 9:21 / 21:9
            webhookUrl: Completion webhook URL
        """
        return self._run(
            clean({"model": model, "imageUrls": imageUrls, "prompt": prompt, "duration": duration, "aspectRatio": aspectRatio, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class QwenVideoTextToVideo(TaskCapability):
    """Qwen Video — Text to Video.

    ``POST /api/octoway/generator/qwen``
    """

    D = Descriptor(id="qwen-video/text-to-video", mode="async", method="POST", path="/api/octoway/generator/qwen", query_path="/api/octoway/info/qwen?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: str, duration: Optional[int] = None, aspectRatio: Optional[str] = None, negativePrompt: Optional[str] = None, promptExtend: Optional[bool] = None, audioUrl: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: wan2.7-t2v / wan2.5-t2v-preview / happyhorse-1.0-t2v / happyhorse-1.1-t2v / wan3.0-video / wan3.0-video-prime (all-in-one: no payload = text-to-video)
            prompt: Video prompt
            duration: Duration in seconds, default 5, affects billing; wan2.5-preview supports only 5 / 10; wan3.0-video/prime 2-30 (pass -1 for smart duration)
            aspectRatio: Ratio / resolution mapping: 16:9 and 9:16 usually map to 1080P; 1:1 maps to 720P
            negativePrompt: Negative prompt
            promptExtend: Whether to extend the prompt, default true
            audioUrl: Optional audio URL when supported
            webhookUrl: Completion webhook URL
        """
        return self._submit(clean({"model": model, "prompt": prompt, "duration": duration, "aspectRatio": aspectRatio, "negativePrompt": negativePrompt, "promptExtend": promptExtend, "audioUrl": audioUrl, "webhookUrl": webhookUrl}, extra), request_options)

    def run(self, *, model: str, prompt: str, duration: Optional[int] = None, aspectRatio: Optional[str] = None, negativePrompt: Optional[str] = None, promptExtend: Optional[bool] = None, audioUrl: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: wan2.7-t2v / wan2.5-t2v-preview / happyhorse-1.0-t2v / happyhorse-1.1-t2v / wan3.0-video / wan3.0-video-prime (all-in-one: no payload = text-to-video)
            prompt: Video prompt
            duration: Duration in seconds, default 5, affects billing; wan2.5-preview supports only 5 / 10; wan3.0-video/prime 2-30 (pass -1 for smart duration)
            aspectRatio: Ratio / resolution mapping: 16:9 and 9:16 usually map to 1080P; 1:1 maps to 720P
            negativePrompt: Negative prompt
            promptExtend: Whether to extend the prompt, default true
            audioUrl: Optional audio URL when supported
            webhookUrl: Completion webhook URL
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "duration": duration, "aspectRatio": aspectRatio, "negativePrompt": negativePrompt, "promptExtend": promptExtend, "audioUrl": audioUrl, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class QwenVideoVideoEdit(TaskCapability):
    """Qwen Video — Video Editing.

    ``POST /api/octoway/generator/qwen``
    """

    D = Descriptor(id="qwen-video/video-edit", mode="async", method="POST", path="/api/octoway/generator/qwen", query_path="/api/octoway/info/qwen?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: str, imageUrls: Optional[List[str]] = None, duration: Optional[int] = None, aspectRatio: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: wan2.7-videoedit / happyhorse-1.0-video-edit
            prompt: Edit instruction
            imageUrls: First item is the source video URL (required, 2-10s, mp4/mov, <=100MB); the rest are reference images for local replacement (jpg/png; wan2.7 <=4, happyhorse <=5)
            duration: Output duration in seconds; default = same as input, truncates only within [2,10]. Post-paid: final charge follows real usage, not this value
            aspectRatio: Ratio / resolution mapping
            webhookUrl: Completion webhook URL
        """
        return self._submit(clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "duration": duration, "aspectRatio": aspectRatio, "webhookUrl": webhookUrl}, extra), request_options)

    def run(self, *, model: str, prompt: str, imageUrls: Optional[List[str]] = None, duration: Optional[int] = None, aspectRatio: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: wan2.7-videoedit / happyhorse-1.0-video-edit
            prompt: Edit instruction
            imageUrls: First item is the source video URL (required, 2-10s, mp4/mov, <=100MB); the rest are reference images for local replacement (jpg/png; wan2.7 <=4, happyhorse <=5)
            duration: Output duration in seconds; default = same as input, truncates only within [2,10]. Post-paid: final charge follows real usage, not this value
            aspectRatio: Ratio / resolution mapping
            webhookUrl: Completion webhook URL
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "duration": duration, "aspectRatio": aspectRatio, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class QwenImageEdit(TaskCapability):
    """Qwen Image — Image Editing.

    ``POST /api/octoway/generator/qwen``
    """

    D = Descriptor(id="qwen/image-edit", mode="async", method="POST", path="/api/octoway/generator/qwen", query_path="/api/octoway/info/qwen?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: str, imageUrls: List[str], aspectRatio: Optional[str] = None, numImages: Optional[int] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: qwen-image-edit-plus / wan2.5-i2i-preview
            prompt: Edit instruction
            imageUrls: Image URL(s) to edit
            aspectRatio: Output ratio
            numImages: Number of images, default 1
            webhookUrl: Completion webhook URL
        """
        return self._submit(clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "aspectRatio": aspectRatio, "numImages": numImages, "webhookUrl": webhookUrl}, extra), request_options)

    def run(self, *, model: str, prompt: str, imageUrls: List[str], aspectRatio: Optional[str] = None, numImages: Optional[int] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: qwen-image-edit-plus / wan2.5-i2i-preview
            prompt: Edit instruction
            imageUrls: Image URL(s) to edit
            aspectRatio: Output ratio
            numImages: Number of images, default 1
            webhookUrl: Completion webhook URL
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "aspectRatio": aspectRatio, "numImages": numImages, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class QwenTextToImage(TaskCapability):
    """Qwen Image — Text to Image.

    ``POST /api/octoway/generator/qwen``
    """

    D = Descriptor(id="qwen/text-to-image", mode="async", method="POST", path="/api/octoway/generator/qwen", query_path="/api/octoway/info/qwen?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: str, aspectRatio: Optional[str] = None, numImages: Optional[int] = None, negativePrompt: Optional[str] = None, promptExtend: Optional[bool] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: qwen-image / qwen-image-plus / qwen-image-2.0 / qwen-image-2.0-pro / qwen-image-max / qwen-image-plus-2026-01-09 / wan2.7-image / wan2.7-image-pro / wan2.5-t2i-preview
            prompt: Image description
            aspectRatio: Output ratio: 1:1 / 16:9 / 9:16 / 4:3 / 3:4 / 2:3 / 3:2 / 21:9
            numImages: Number of images, default 1 (affects billing)
            negativePrompt: Negative prompt
            promptExtend: Whether to extend the prompt, default true
            webhookUrl: Completion webhook URL
        """
        return self._submit(clean({"model": model, "prompt": prompt, "aspectRatio": aspectRatio, "numImages": numImages, "negativePrompt": negativePrompt, "promptExtend": promptExtend, "webhookUrl": webhookUrl}, extra), request_options)

    def run(self, *, model: str, prompt: str, aspectRatio: Optional[str] = None, numImages: Optional[int] = None, negativePrompt: Optional[str] = None, promptExtend: Optional[bool] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: qwen-image / qwen-image-plus / qwen-image-2.0 / qwen-image-2.0-pro / qwen-image-max / qwen-image-plus-2026-01-09 / wan2.7-image / wan2.7-image-pro / wan2.5-t2i-preview
            prompt: Image description
            aspectRatio: Output ratio: 1:1 / 16:9 / 9:16 / 4:3 / 3:4 / 2:3 / 3:2 / 21:9
            numImages: Number of images, default 1 (affects billing)
            negativePrompt: Negative prompt
            promptExtend: Whether to extend the prompt, default true
            webhookUrl: Completion webhook URL
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "aspectRatio": aspectRatio, "numImages": numImages, "negativePrompt": negativePrompt, "promptExtend": promptExtend, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class Seedance2Frames(TaskCapability):
    """Seedance 2 — First/Last Frame Video.

    ``POST /api/octoway/generator/seedance2``
    """

    D = Descriptor(id="seedance2/frames", mode="async", method="POST", path="/api/octoway/generator/seedance2", query_path="/api/octoway/info/seedance2?id={id}", content_type="application/json")

    def submit(self, *, model: Optional[str] = None, firstFrameUrl: str, lastFrameUrl: Optional[str] = None, prompt: Optional[str] = None, seconds: Optional[int] = None, resolution: Optional[str] = None, generateAudio: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Fixed seedance2
            firstFrameUrl: First-frame image URL (required)
            lastFrameUrl: Last-frame image URL (optional; produces a first-to-last transition)
            prompt: Transition / camera description (optional)
            seconds: Duration (sec) 4-15, default 5 (alias duration)
            resolution: Resolution 480p / 720p, default 720p
            generateAudio: Whether to generate audio, default false
        """
        return self._submit(clean({"model": model, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "prompt": prompt, "seconds": seconds, "resolution": resolution, "generateAudio": generateAudio}, extra), request_options)

    def run(self, *, model: Optional[str] = None, firstFrameUrl: str, lastFrameUrl: Optional[str] = None, prompt: Optional[str] = None, seconds: Optional[int] = None, resolution: Optional[str] = None, generateAudio: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Fixed seedance2
            firstFrameUrl: First-frame image URL (required)
            lastFrameUrl: Last-frame image URL (optional; produces a first-to-last transition)
            prompt: Transition / camera description (optional)
            seconds: Duration (sec) 4-15, default 5 (alias duration)
            resolution: Resolution 480p / 720p, default 720p
            generateAudio: Whether to generate audio, default false
        """
        return self._run(
            clean({"model": model, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "prompt": prompt, "seconds": seconds, "resolution": resolution, "generateAudio": generateAudio}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class Seedance2ImageToVideo(TaskCapability):
    """Seedance 2 — Image to Video.

    ``POST /api/octoway/generator/seedance2``
    """

    D = Descriptor(id="seedance2/image-to-video", mode="async", method="POST", path="/api/octoway/generator/seedance2", query_path="/api/octoway/info/seedance2?id={id}", content_type="application/json")

    def submit(self, *, model: Optional[str] = None, prompt: Optional[str] = None, imageUrls: Optional[List[Any]] = None, seconds: Optional[int] = None, resolution: Optional[str] = None, generateAudio: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Fixed seedance2
            prompt: Video description (optional for image-to-video)
            imageUrls: Reference image URL array (<=2, must be publicly reachable)
            seconds: Duration (sec) 4-15, default 5
            resolution: Resolution 480p / 720p, default 720p
            generateAudio: Whether to generate audio, default false
        """
        return self._submit(clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "seconds": seconds, "resolution": resolution, "generateAudio": generateAudio}, extra), request_options)

    def run(self, *, model: Optional[str] = None, prompt: Optional[str] = None, imageUrls: Optional[List[Any]] = None, seconds: Optional[int] = None, resolution: Optional[str] = None, generateAudio: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Fixed seedance2
            prompt: Video description (optional for image-to-video)
            imageUrls: Reference image URL array (<=2, must be publicly reachable)
            seconds: Duration (sec) 4-15, default 5
            resolution: Resolution 480p / 720p, default 720p
            generateAudio: Whether to generate audio, default false
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "seconds": seconds, "resolution": resolution, "generateAudio": generateAudio}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class Seedance2Seedance10(TaskCapability):
    """Seedance 2 — Seedance 1.0 (Text / Image).

    ``POST /api/octoway/generator/seedance2``
    """

    D = Descriptor(id="seedance2/seedance-1.0", mode="async", method="POST", path="/api/octoway/generator/seedance2", query_path="/api/octoway/info/seedance2?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: Optional[str] = None, seconds: Optional[int] = None, resolution: Optional[str] = None, ratio: Optional[str] = None, imageUrls: Optional[List[Any]] = None, firstFrameUrl: Optional[str] = None, lastFrameUrl: Optional[str] = None, seed: Optional[int] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: seedance-1.0-pro / seedance-1.0-pro-fast
            prompt: Video description (required for text-to-video, optional with images)
            seconds: Duration (sec) 3-10, default 5 (alias duration)
            resolution: 480P / 720P / 1080P / 2K / 4K, default 720P
            ratio: Aspect ratio, e.g. 16:9 / 9:16 / 1:1 (image mode follows the first frame)
            imageUrls: Image mode: ≤2 images used as first / last frame in order (or pass firstFrameUrl / lastFrameUrl)
            firstFrameUrl: First / last frame image URL (optional)
            lastFrameUrl: First / last frame image URL (optional)
            seed: Random seed (optional)
        """
        return self._submit(clean({"model": model, "prompt": prompt, "seconds": seconds, "resolution": resolution, "ratio": ratio, "imageUrls": imageUrls, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "seed": seed}, extra), request_options)

    def run(self, *, model: str, prompt: Optional[str] = None, seconds: Optional[int] = None, resolution: Optional[str] = None, ratio: Optional[str] = None, imageUrls: Optional[List[Any]] = None, firstFrameUrl: Optional[str] = None, lastFrameUrl: Optional[str] = None, seed: Optional[int] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: seedance-1.0-pro / seedance-1.0-pro-fast
            prompt: Video description (required for text-to-video, optional with images)
            seconds: Duration (sec) 3-10, default 5 (alias duration)
            resolution: 480P / 720P / 1080P / 2K / 4K, default 720P
            ratio: Aspect ratio, e.g. 16:9 / 9:16 / 1:1 (image mode follows the first frame)
            imageUrls: Image mode: ≤2 images used as first / last frame in order (or pass firstFrameUrl / lastFrameUrl)
            firstFrameUrl: First / last frame image URL (optional)
            lastFrameUrl: First / last frame image URL (optional)
            seed: Random seed (optional)
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "seconds": seconds, "resolution": resolution, "ratio": ratio, "imageUrls": imageUrls, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "seed": seed}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class Seedance2TextToVideo(TaskCapability):
    """Seedance 2 — Text to Video.

    ``POST /api/octoway/generator/seedance2``
    """

    D = Descriptor(id="seedance2/text-to-video", mode="async", method="POST", path="/api/octoway/generator/seedance2", query_path="/api/octoway/info/seedance2?id={id}", content_type="application/json")

    def submit(self, *, model: Optional[str] = None, prompt: str, seconds: Optional[int] = None, resolution: Optional[str] = None, ratio: Optional[str] = None, size: Optional[str] = None, generateAudio: Optional[bool] = None, seed: Optional[int] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Fixed seedance2 (default)
            prompt: Video description
            seconds: Duration (sec) 4-15, default 5 (alias duration)
            resolution: Resolution 480p / 720p, default 720p (1080p downgrades to 720p)
            ratio: Ratio auto / 21:9 / 16:9 / 4:3 / 1:1 / 3:4 / 9:16 (or use size)
            size: Pixel size e.g. 1280x720 (or use ratio)
            generateAudio: Whether to generate audio, default false
            seed: Random seed (optional)
        """
        return self._submit(clean({"model": model, "prompt": prompt, "seconds": seconds, "resolution": resolution, "ratio": ratio, "size": size, "generateAudio": generateAudio, "seed": seed}, extra), request_options)

    def run(self, *, model: Optional[str] = None, prompt: str, seconds: Optional[int] = None, resolution: Optional[str] = None, ratio: Optional[str] = None, size: Optional[str] = None, generateAudio: Optional[bool] = None, seed: Optional[int] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Fixed seedance2 (default)
            prompt: Video description
            seconds: Duration (sec) 4-15, default 5 (alias duration)
            resolution: Resolution 480p / 720p, default 720p (1080p downgrades to 720p)
            ratio: Ratio auto / 21:9 / 16:9 / 4:3 / 1:1 / 3:4 / 9:16 (or use size)
            size: Pixel size e.g. 1280x720 (or use ratio)
            generateAudio: Whether to generate audio, default false
            seed: Random seed (optional)
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "seconds": seconds, "resolution": resolution, "ratio": ratio, "size": size, "generateAudio": generateAudio, "seed": seed}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SeedreamImageToImage(TaskCapability):
    """Seedream — Reference to Image.

    ``POST /api/octoway/generator/seedream``
    """

    D = Descriptor(id="seedream/image-to-image", mode="async", method="POST", path="/api/octoway/generator/seedream", query_path="/api/octoway/info/seedream?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: Optional[str] = None, imageUrls: List[Any], resolution: Optional[str] = None, aspectRatio: Optional[str] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: seedream-5.0-pro / seedream-5.0-lite / seedream-4.5 / seedream-4.0
            prompt: Image description (optional)
            imageUrls: Reference image URL array (publicly reachable); limit per the table
            resolution: 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by seedream-5.0-pro / seedream-5.0-lite / seedream-4.5 / seedream-4.0 (others use the default output and reject it)
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return self._submit(clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "resolution": resolution, "aspectRatio": aspectRatio, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options)

    def run(self, *, model: str, prompt: Optional[str] = None, imageUrls: List[Any], resolution: Optional[str] = None, aspectRatio: Optional[str] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: seedream-5.0-pro / seedream-5.0-lite / seedream-4.5 / seedream-4.0
            prompt: Image description (optional)
            imageUrls: Reference image URL array (publicly reachable); limit per the table
            resolution: 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by seedream-5.0-pro / seedream-5.0-lite / seedream-4.5 / seedream-4.0 (others use the default output and reject it)
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "resolution": resolution, "aspectRatio": aspectRatio, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SeedreamTextToImage(TaskCapability):
    """Seedream — Text to Image.

    ``POST /api/octoway/generator/seedream``
    """

    D = Descriptor(id="seedream/text-to-image", mode="async", method="POST", path="/api/octoway/generator/seedream", query_path="/api/octoway/info/seedream?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: str, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: seedream-5.0-pro / seedream-5.0-lite / seedream-4.5 / seedream-4.0
            prompt: Image description
            resolution: 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by seedream-5.0-pro / seedream-5.0-lite / seedream-4.5 / seedream-4.0 (others use the default output and reject it)
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return self._submit(clean({"model": model, "prompt": prompt, "resolution": resolution, "aspectRatio": aspectRatio, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options)

    def run(self, *, model: str, prompt: str, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: seedream-5.0-pro / seedream-5.0-lite / seedream-4.5 / seedream-4.0
            prompt: Image description
            resolution: 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by seedream-5.0-pro / seedream-5.0-lite / seedream-4.5 / seedream-4.0 (others use the default output and reject it)
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "resolution": resolution, "aspectRatio": aspectRatio, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SoraImageToImage(TaskCapability):
    """GPT-Image — Image to Image.

    ``POST /api/octoway/generator/gpt-image``
    """

    D = Descriptor(id="sora/image-to-image", mode="async", method="POST", path="/api/octoway/generator/gpt-image", query_path="/api/octoway/info/gpt-image?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: str, filesUrl: List[str], size: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: gpt-image-1 / gpt-image-1.5 / gpt-image-2 / gpt-image-2.5-flare / gpt-image-2.5-sunburst
            prompt: Image description (1–4000 chars)
            filesUrl: Reference image URL(s)
            size: Prefer official pixel sizes (default 1024x1024). Square 1024x1024 / 2048x2048(2K); landscape 1536x1024 / 1792x1024 / 1920x1080 / 2048x1152(2K) / 3840x2160(4K); portrait 1024x1536 / 1024x1792 / 1080x1920 / 2160x3840(4K). Ratio aliases 1:1 / 2:3 / 3:2 / 16:9 / 9:16 are legacy-only (not recommended); invalid/missing falls back to 1024x1024
        """
        return self._submit(clean({"model": model, "prompt": prompt, "filesUrl": filesUrl, "size": size}, extra), request_options)

    def run(self, *, model: str, prompt: str, filesUrl: List[str], size: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: gpt-image-1 / gpt-image-1.5 / gpt-image-2 / gpt-image-2.5-flare / gpt-image-2.5-sunburst
            prompt: Image description (1–4000 chars)
            filesUrl: Reference image URL(s)
            size: Prefer official pixel sizes (default 1024x1024). Square 1024x1024 / 2048x2048(2K); landscape 1536x1024 / 1792x1024 / 1920x1080 / 2048x1152(2K) / 3840x2160(4K); portrait 1024x1536 / 1024x1792 / 1080x1920 / 2160x3840(4K). Ratio aliases 1:1 / 2:3 / 3:2 / 16:9 / 9:16 are legacy-only (not recommended); invalid/missing falls back to 1024x1024
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "filesUrl": filesUrl, "size": size}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SoraSyncCall(DirectCapability):
    """GPT-Image — Synchronous call (GPT-Image).

    ``POST /v1/images/generations``
    """

    D = Descriptor(id="sora/sync-call", mode="sync", method="POST", path="/v1/images/generations", content_type="application/json")

    def run(self, *, model: str, prompt: str, size: Optional[str] = None, response_format: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Any:
        """Send the request and return the result directly (no polling).

        Args:
            model: gpt-image-1 / gpt-image-1.5 / gpt-image-2 / gpt-image-2.5-flare / gpt-image-2.5-sunburst
            prompt: Image description
            size: Output size (official pixels, default 1024x1024)
            response_format: url (a stable, long-lived link on our CDN — it does not expire shortly after generation) or b64_json (inline image data; gpt-image-1 often returns this)
        """
        return self._run(clean({"model": model, "prompt": prompt, "size": size, "response_format": response_format}, extra), request_options)


class SoraSyncCallEdits(DirectCapability):
    """GPT-Image — Image-to-image (edits).

    ``POST /v1/images/edits``
    """

    D = Descriptor(id="sora/sync-call#edits", mode="sync", method="POST", path="/v1/images/edits", content_type="multipart/form-data", form_names={"image":"image[]"}, file_fields=("image", "mask",))

    def run(self, *, model: str, image: List[Uploadable], prompt: str, mask: Optional[Uploadable] = None, size: Optional[str] = None, response_format: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Any:
        """Send the request and return the result directly (no polling).

        Args:
            model: gpt-image-1 / gpt-image-1.5 / gpt-image-2 / gpt-image-2.5-flare / gpt-image-2.5-sunburst
            image: Reference image file(s) (repeat the image[] field for multiple). png / jpg / webp
            prompt: Edit / redraw description
            mask: Optional. Inpainting mask (transparent area = region to redraw); must match the reference image size
            size: Output size (official pixels, default 1024x1024)
            response_format: url (our CDN link) or b64_json (inline image data)
        """
        return self._run(clean({"model": model, "image": image, "prompt": prompt, "mask": mask, "size": size, "response_format": response_format}, extra), request_options)


class SoraSyncCallVariations(DirectCapability):
    """GPT-Image — Image variations.

    ``POST /v1/images/variations``
    """

    D = Descriptor(id="sora/sync-call#variations", mode="sync", method="POST", path="/v1/images/variations", content_type="multipart/form-data", form_names={"image":"image[]"}, file_fields=("image",))

    def run(self, *, model: str, image: List[Uploadable], size: Optional[str] = None, response_format: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Any:
        """Send the request and return the result directly (no polling).

        Args:
            model: gpt-image-1 / gpt-image-1.5 / gpt-image-2 / gpt-image-2.5-flare / gpt-image-2.5-sunburst
            image: Reference image file (single). png / jpg / webp
            size: Output size (official pixels, default 1024x1024)
            response_format: url (our CDN link) or b64_json (inline image data)
        """
        return self._run(clean({"model": model, "image": image, "size": size, "response_format": response_format}, extra), request_options)


class SoraTextToImage(TaskCapability):
    """GPT-Image — Text to Image.

    ``POST /api/octoway/generator/gpt-image``
    """

    D = Descriptor(id="sora/text-to-image", mode="async", method="POST", path="/api/octoway/generator/gpt-image", query_path="/api/octoway/info/gpt-image?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: str, size: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: gpt-image-1 / gpt-image-1.5 / gpt-image-2 / gpt-image-2.5-flare / gpt-image-2.5-sunburst
            prompt: Image description (1–4000 chars)
            size: Prefer official pixel sizes (default 1024x1024). Square 1024x1024 / 2048x2048(2K); landscape 1536x1024 / 1792x1024 / 1920x1080 / 2048x1152(2K) / 3840x2160(4K); portrait 1024x1536 / 1024x1792 / 1080x1920 / 2160x3840(4K). Ratio aliases 1:1 / 2:3 / 3:2 / 16:9 / 9:16 are legacy-only (not recommended); invalid/missing falls back to 1024x1024
        """
        return self._submit(clean({"model": model, "prompt": prompt, "size": size}, extra), request_options)

    def run(self, *, model: str, prompt: str, size: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: gpt-image-1 / gpt-image-1.5 / gpt-image-2 / gpt-image-2.5-flare / gpt-image-2.5-sunburst
            prompt: Image description (1–4000 chars)
            size: Prefer official pixel sizes (default 1024x1024). Square 1024x1024 / 2048x2048(2K); landscape 1536x1024 / 1792x1024 / 1920x1080 / 2048x1152(2K) / 3840x2160(4K); portrait 1024x1536 / 1024x1792 / 1080x1920 / 2160x3840(4K). Ratio aliases 1:1 / 2:3 / 3:2 / 16:9 / 9:16 are legacy-only (not recommended); invalid/missing falls back to 1024x1024
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "size": size}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class Sora2ImageToVideo(TaskCapability):
    """Sora 2 — Image to Video.

    ``POST /api/octoway/generator/sora2``
    """

    D = Descriptor(id="sora2/image-to-video", mode="async", method="POST", path="/api/octoway/generator/sora2", query_path="/api/octoway/info/sora2?id={id}", content_type="application/json")

    def submit(self, *, model: Optional[str] = None, prompt: str, url: str, aspectRatio: Optional[str] = None, duration: Optional[int] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Fixed sora-2
            prompt: Video description
            url: Input image URL
            aspectRatio: Ratio 16:9 / 9:16
            duration: Duration (sec) 4 / 8 / 12
        """
        return self._submit(clean({"model": model, "prompt": prompt, "url": url, "aspectRatio": aspectRatio, "duration": duration}, extra), request_options)

    def run(self, *, model: Optional[str] = None, prompt: str, url: str, aspectRatio: Optional[str] = None, duration: Optional[int] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Fixed sora-2
            prompt: Video description
            url: Input image URL
            aspectRatio: Ratio 16:9 / 9:16
            duration: Duration (sec) 4 / 8 / 12
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "url": url, "aspectRatio": aspectRatio, "duration": duration}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class Sora2TextToVideo(TaskCapability):
    """Sora 2 — Text to Video.

    ``POST /api/octoway/generator/sora2``
    """

    D = Descriptor(id="sora2/text-to-video", mode="async", method="POST", path="/api/octoway/generator/sora2", query_path="/api/octoway/info/sora2?id={id}", content_type="application/json")

    def submit(self, *, model: Optional[str] = None, prompt: str, aspectRatio: Optional[str] = None, duration: Optional[int] = None, size: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Fixed sora-2
            prompt: Video description
            aspectRatio: Ratio 16:9 / 9:16, default 9:16
            duration: Duration (sec) 4 / 8 / 12, default 8
            size: small / large (no billing impact)
        """
        return self._submit(clean({"model": model, "prompt": prompt, "aspectRatio": aspectRatio, "duration": duration, "size": size}, extra), request_options)

    def run(self, *, model: Optional[str] = None, prompt: str, aspectRatio: Optional[str] = None, duration: Optional[int] = None, size: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Fixed sora-2
            prompt: Video description
            aspectRatio: Ratio 16:9 / 9:16, default 9:16
            duration: Duration (sec) 4 / 8 / 12, default 8
            size: small / large (no billing impact)
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "aspectRatio": aspectRatio, "duration": duration, "size": size}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SunoAddInstrumental(TaskCapability):
    """Suno — Add Instrumental.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/add-instrumental", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="add_instrumental")

    def submit(self, *, model: str, clipId: str, rangeStartS: float, rangeEndS: float, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Model version (v6 recommended)
            clipId: Source clip ID
            rangeStartS: Start second of the section
            rangeEndS: End second of the section
        """
        return self._submit(clean({"model": model, "clipId": clipId, "rangeStartS": rangeStartS, "rangeEndS": rangeEndS}, extra), request_options)

    def run(self, *, model: str, clipId: str, rangeStartS: float, rangeEndS: float, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Model version (v6 recommended)
            clipId: Source clip ID
            rangeStartS: Start second of the section
            rangeEndS: End second of the section
        """
        return self._run(
            clean({"model": model, "clipId": clipId, "rangeStartS": rangeStartS, "rangeEndS": rangeEndS}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SunoAddVocals(TaskCapability):
    """Suno — Add Vocals.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/add-vocals", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="add_vocals")

    def submit(self, *, model: str, clipId: str, rangeStartS: float, rangeEndS: float, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Model version (v6 recommended)
            clipId: Source clip ID
            rangeStartS: Start second of the section
            rangeEndS: End second of the section
        """
        return self._submit(clean({"model": model, "clipId": clipId, "rangeStartS": rangeStartS, "rangeEndS": rangeEndS}, extra), request_options)

    def run(self, *, model: str, clipId: str, rangeStartS: float, rangeEndS: float, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Model version (v6 recommended)
            clipId: Source clip ID
            rangeStartS: Start second of the section
            rangeEndS: End second of the section
        """
        return self._run(
            clean({"model": model, "clipId": clipId, "rangeStartS": rangeStartS, "rangeEndS": rangeEndS}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SunoAdjustSpeed(TaskCapability):
    """Suno — Adjust Speed.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/adjust-speed", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="adjustSpeed")

    def submit(self, *, clipId: str, speedMultiplier: float, keepPitch: Optional[bool] = None, title: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            clipId: Source clip ID
            speedMultiplier: Speed multiplier, 0.25-4.0 (1.0 = original)
            keepPitch: Keep original pitch (true recommended)
            title: New title (optional)
        """
        return self._submit(clean({"clipId": clipId, "speedMultiplier": speedMultiplier, "keepPitch": keepPitch, "title": title}, extra), request_options)

    def run(self, *, clipId: str, speedMultiplier: float, keepPitch: Optional[bool] = None, title: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            clipId: Source clip ID
            speedMultiplier: Speed multiplier, 0.25-4.0 (1.0 = original)
            keepPitch: Keep original pitch (true recommended)
            title: New title (optional)
        """
        return self._run(
            clean({"clipId": clipId, "speedMultiplier": speedMultiplier, "keepPitch": keepPitch, "title": title}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SunoAudioCrop(TaskCapability):
    """Suno — Crop.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/audio-crop", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="audioCrop")

    def submit(self, *, clipId: str, cropStartS: float, cropEndS: float, isCropRemove: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            clipId: Source clip ID
            cropStartS: Crop start second
            cropEndS: Crop end second
            isCropRemove: false = keep selection (default) / true = remove selection
        """
        return self._submit(clean({"clipId": clipId, "cropStartS": cropStartS, "cropEndS": cropEndS, "isCropRemove": isCropRemove}, extra), request_options)

    def run(self, *, clipId: str, cropStartS: float, cropEndS: float, isCropRemove: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            clipId: Source clip ID
            cropStartS: Crop start second
            cropEndS: Crop end second
            isCropRemove: false = keep selection (default) / true = remove selection
        """
        return self._run(
            clean({"clipId": clipId, "cropStartS": cropStartS, "cropEndS": cropEndS, "isCropRemove": isCropRemove}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SunoAudioFade(TaskCapability):
    """Suno — Fade In / Out.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/audio-fade", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="audioFade")

    def submit(self, *, clipId: str, fadeInTime: Optional[float] = None, fadeOutTime: Optional[float] = None, title: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            clipId: Source clip ID
            fadeInTime: Fade-in end time (seconds); either this or fadeOutTime
            fadeOutTime: Fade-out start time (seconds); either this or fadeInTime
            title: Title after the op (optional)
        """
        return self._submit(clean({"clipId": clipId, "fadeInTime": fadeInTime, "fadeOutTime": fadeOutTime, "title": title}, extra), request_options)

    def run(self, *, clipId: str, fadeInTime: Optional[float] = None, fadeOutTime: Optional[float] = None, title: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            clipId: Source clip ID
            fadeInTime: Fade-in end time (seconds); either this or fadeOutTime
            fadeOutTime: Fade-out start time (seconds); either this or fadeInTime
            title: Title after the op (optional)
        """
        return self._run(
            clean({"clipId": clipId, "fadeInTime": fadeInTime, "fadeOutTime": fadeOutTime, "title": title}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SunoCover(TaskCapability):
    """Suno — Cover.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/cover", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="cover")

    def submit(self, *, model: str, clipId: str, customMode: Optional[bool] = None, prompt: Optional[str] = None, tags: Optional[str] = None, title: Optional[str] = None, vocalGender: Optional[Literal["m", "f"]] = None, makeInstrumental: Optional[bool] = None, styleWeight: Optional[float] = None, audioWeight: Optional[float] = None, weirdnessConstraint: Optional[float] = None, personaId: Optional[str] = None, artistClipId: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Model version (v6 recommended)
            clipId: ID of the clip to cover
            customMode: Custom mode: when true, prompt is exact lyrics; when false, a style description
            prompt: Style / rework description, e.g. "make it a female reggae voice"
            tags: Target style tags, e.g. Hip-Hop/Rap, Happy
            title: Song title
            vocalGender: Vocal gender: m (male) / f (female)
            makeInstrumental: Instrumental only (no vocals), default false
            styleWeight: Style weight; higher sticks closer to tags
            audioWeight: Original-audio influence weight (for audio-based tasks)
            weirdnessConstraint: Creativity / weirdness; higher is bolder
            personaId: Voice persona ID (sing with a persona)
            artistClipId: Reference clip ID for style
        """
        return self._submit(clean({"model": model, "clipId": clipId, "customMode": customMode, "prompt": prompt, "tags": tags, "title": title, "vocalGender": vocalGender, "makeInstrumental": makeInstrumental, "styleWeight": styleWeight, "audioWeight": audioWeight, "weirdnessConstraint": weirdnessConstraint, "personaId": personaId, "artistClipId": artistClipId}, extra), request_options)

    def run(self, *, model: str, clipId: str, customMode: Optional[bool] = None, prompt: Optional[str] = None, tags: Optional[str] = None, title: Optional[str] = None, vocalGender: Optional[Literal["m", "f"]] = None, makeInstrumental: Optional[bool] = None, styleWeight: Optional[float] = None, audioWeight: Optional[float] = None, weirdnessConstraint: Optional[float] = None, personaId: Optional[str] = None, artistClipId: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Model version (v6 recommended)
            clipId: ID of the clip to cover
            customMode: Custom mode: when true, prompt is exact lyrics; when false, a style description
            prompt: Style / rework description, e.g. "make it a female reggae voice"
            tags: Target style tags, e.g. Hip-Hop/Rap, Happy
            title: Song title
            vocalGender: Vocal gender: m (male) / f (female)
            makeInstrumental: Instrumental only (no vocals), default false
            styleWeight: Style weight; higher sticks closer to tags
            audioWeight: Original-audio influence weight (for audio-based tasks)
            weirdnessConstraint: Creativity / weirdness; higher is bolder
            personaId: Voice persona ID (sing with a persona)
            artistClipId: Reference clip ID for style
        """
        return self._run(
            clean({"model": model, "clipId": clipId, "customMode": customMode, "prompt": prompt, "tags": tags, "title": title, "vocalGender": vocalGender, "makeInstrumental": makeInstrumental, "styleWeight": styleWeight, "audioWeight": audioWeight, "weirdnessConstraint": weirdnessConstraint, "personaId": personaId, "artistClipId": artistClipId}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SunoCreate(TaskCapability):
    """Suno — Create New Music.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/create", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="create")

    def submit(self, *, model: str, prompt: Optional[str] = None, tags: Optional[str] = None, title: Optional[str] = None, customMode: Optional[bool] = None, negativeTags: Optional[Union[str, List[Any]]] = None, vocalGender: Optional[Literal["m", "f"]] = None, makeInstrumental: Optional[bool] = None, styleWeight: Optional[float] = None, audioWeight: Optional[float] = None, weirdnessConstraint: Optional[float] = None, personaId: Optional[str] = None, artistClipId: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Model version: v6 (v6 Pro — strongest and most balanced, recommended default) / v6-mini (lighter, less resource-hungry) / v6-wild (better for experimental, wilder styles). Legacy v55 / v50 / v45+ / v45 / v45-lite / v40 are still accepted but always run as v6 Pro; to use mini / wild you must pass v6-mini / v6-wild explicitly.
            prompt: Style description, or exact lyrics in custom mode
            tags: Style tags, e.g. Pop, Upbeat
            title: Song title
            customMode: Custom mode: when true, prompt is exact lyrics; when false, a style description
            negativeTags: Style tags to exclude
            vocalGender: Vocal gender: m (male) / f (female)
            makeInstrumental: Instrumental only (no vocals), default false
            styleWeight: Style weight; higher sticks closer to tags
            audioWeight: Original-audio influence weight (for audio-based tasks)
            weirdnessConstraint: Creativity / weirdness; higher is bolder
            personaId: Voice persona ID (sing with a persona)
            artistClipId: Reference clip ID for style
        """
        return self._submit(clean({"model": model, "prompt": prompt, "tags": tags, "title": title, "customMode": customMode, "negativeTags": negativeTags, "vocalGender": vocalGender, "makeInstrumental": makeInstrumental, "styleWeight": styleWeight, "audioWeight": audioWeight, "weirdnessConstraint": weirdnessConstraint, "personaId": personaId, "artistClipId": artistClipId}, extra), request_options)

    def run(self, *, model: str, prompt: Optional[str] = None, tags: Optional[str] = None, title: Optional[str] = None, customMode: Optional[bool] = None, negativeTags: Optional[Union[str, List[Any]]] = None, vocalGender: Optional[Literal["m", "f"]] = None, makeInstrumental: Optional[bool] = None, styleWeight: Optional[float] = None, audioWeight: Optional[float] = None, weirdnessConstraint: Optional[float] = None, personaId: Optional[str] = None, artistClipId: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Model version: v6 (v6 Pro — strongest and most balanced, recommended default) / v6-mini (lighter, less resource-hungry) / v6-wild (better for experimental, wilder styles). Legacy v55 / v50 / v45+ / v45 / v45-lite / v40 are still accepted but always run as v6 Pro; to use mini / wild you must pass v6-mini / v6-wild explicitly.
            prompt: Style description, or exact lyrics in custom mode
            tags: Style tags, e.g. Pop, Upbeat
            title: Song title
            customMode: Custom mode: when true, prompt is exact lyrics; when false, a style description
            negativeTags: Style tags to exclude
            vocalGender: Vocal gender: m (male) / f (female)
            makeInstrumental: Instrumental only (no vocals), default false
            styleWeight: Style weight; higher sticks closer to tags
            audioWeight: Original-audio influence weight (for audio-based tasks)
            weirdnessConstraint: Creativity / weirdness; higher is bolder
            personaId: Voice persona ID (sing with a persona)
            artistClipId: Reference clip ID for style
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "tags": tags, "title": title, "customMode": customMode, "negativeTags": negativeTags, "vocalGender": vocalGender, "makeInstrumental": makeInstrumental, "styleWeight": styleWeight, "audioWeight": audioWeight, "weirdnessConstraint": weirdnessConstraint, "personaId": personaId, "artistClipId": artistClipId}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SunoCustomModel(TaskCapability):
    """Suno — Custom Model.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/custom-model", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="customModel")

    def submit(self, *, audioUrl: List[str], name: str, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            audioUrl: Array of training audio URLs (>=6 downloadable links)
            name: Custom model name
        """
        return self._submit(clean({"audioUrl": audioUrl, "name": name}, extra), request_options)

    def run(self, *, audioUrl: List[str], name: str, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            audioUrl: Array of training audio URLs (>=6 downloadable links)
            name: Custom model name
        """
        return self._run(
            clean({"audioUrl": audioUrl, "name": name}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SunoDownload(DirectCapability):
    """Suno — Song Download.

    ``POST /api/octoway/v2/suno/download``
    """

    D = Descriptor(id="suno/download", mode="sync", method="POST", path="/api/octoway/v2/suno/download", content_type="application/json", task="download")

    def run(self, *, clipId: Optional[str] = None, url: Optional[str] = None, taskId: Optional[str] = None, clipIndex: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Any:
        """Send the request and return the result directly (no polling).

        Args:
            clipId: Song clip ID. Exactly one of clipId / url / taskId is required (if several are sent, priority is clipId > url > taskId)
            url: Suno song page URL, e.g. https://suno.com/song/<clipId>; the ID is extracted automatically (one of the three)
            taskId: One of your suno task IDs (the one returned on submit and used with GET /api/octoway/info/suno?id=); the clip ID is resolved from that task automatically (one of the three). If the task result is queryable, it is downloadable — ownership is not checked here either. For export tasks (mp4 / wav / timeline / downbeats) that have no clip list, the clip ID submitted with the task is used
            clipIndex: Used with taskId: a generation task usually yields 2 songs — pick which one (0-based, default 0). One call downloads one song; if out of range, the error tells you how many songs the task actually has
        """
        return self._run(clean({"clipId": clipId, "url": url, "taskId": taskId, "clipIndex": clipIndex}, extra), request_options)


class SunoExport(TaskCapability):
    """Suno — Export MP4 / WAV / Timeline / Downbeats.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/export", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="mp4")

    def submit(self, *, clipId: str, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            clipId: Source clip ID
        """
        return self._submit(clean({"clipId": clipId}, extra), request_options)

    def run(self, *, clipId: str, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            clipId: Source clip ID
        """
        return self._run(
            clean({"clipId": clipId}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SunoExtend(TaskCapability):
    """Suno — Extend Song.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/extend", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="extend")

    def submit(self, *, model: str, clipId: str, continueAt: Optional[float] = None, styleWeight: Optional[float] = None, audioWeight: Optional[float] = None, weirdnessConstraint: Optional[float] = None, personaId: Optional[str] = None, artistClipId: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Model version (v6 recommended)
            clipId: ID of the clip to extend
            continueAt: Second to continue from
            styleWeight: Style weight; higher sticks closer to tags
            audioWeight: Original-audio influence weight (for audio-based tasks)
            weirdnessConstraint: Creativity / weirdness; higher is bolder
            personaId: Voice persona ID (sing with a persona)
            artistClipId: Reference clip ID for style
        """
        return self._submit(clean({"model": model, "clipId": clipId, "continueAt": continueAt, "styleWeight": styleWeight, "audioWeight": audioWeight, "weirdnessConstraint": weirdnessConstraint, "personaId": personaId, "artistClipId": artistClipId}, extra), request_options)

    def run(self, *, model: str, clipId: str, continueAt: Optional[float] = None, styleWeight: Optional[float] = None, audioWeight: Optional[float] = None, weirdnessConstraint: Optional[float] = None, personaId: Optional[str] = None, artistClipId: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Model version (v6 recommended)
            clipId: ID of the clip to extend
            continueAt: Second to continue from
            styleWeight: Style weight; higher sticks closer to tags
            audioWeight: Original-audio influence weight (for audio-based tasks)
            weirdnessConstraint: Creativity / weirdness; higher is bolder
            personaId: Voice persona ID (sing with a persona)
            artistClipId: Reference clip ID for style
        """
        return self._run(
            clean({"model": model, "clipId": clipId, "continueAt": continueAt, "styleWeight": styleWeight, "audioWeight": audioWeight, "weirdnessConstraint": weirdnessConstraint, "personaId": personaId, "artistClipId": artistClipId}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SunoGenStemAll(TaskCapability):
    """Suno — Get Instrument Stems (MIDI).

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/gen-stem-all", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="gen_stem_all")

    def submit(self, *, clipId: str, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            clipId: ID of the song clip to split
        """
        return self._submit(clean({"clipId": clipId}, extra), request_options)

    def run(self, *, clipId: str, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            clipId: ID of the song clip to split
        """
        return self._run(
            clean({"clipId": clipId}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SunoGenStemTwo(TaskCapability):
    """Suno — Vocal + Instrumental Split.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/gen-stem-two", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="gen_stem_two")

    def submit(self, *, clipId: str, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            clipId: ID of the song clip to split
        """
        return self._submit(clean({"clipId": clipId}, extra), request_options)

    def run(self, *, clipId: str, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            clipId: ID of the song clip to split
        """
        return self._run(
            clean({"clipId": clipId}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SunoImageGenerate(TaskCapability):
    """Suno — Cover Image.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/image-generate", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="imageGenerate")

    def submit(self, *, prompt: str, imageGenCategory: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            prompt: Cover image description
            imageGenCategory: basic (default, 2) / advanced (80)
        """
        return self._submit(clean({"prompt": prompt, "imageGenCategory": imageGenCategory}, extra), request_options)

    def run(self, *, prompt: str, imageGenCategory: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            prompt: Cover image description
            imageGenCategory: basic (default, 2) / advanced (80)
        """
        return self._run(
            clean({"prompt": prompt, "imageGenCategory": imageGenCategory}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SunoInspiration(TaskCapability):
    """Suno — Generate from Inspiration.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/inspiration", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="inspiration")

    def submit(self, *, model: str, playlistId: str, prompt: Optional[str] = None, personaId: Optional[str] = None, styleWeight: Optional[float] = None, audioWeight: Optional[float] = None, weirdnessConstraint: Optional[float] = None, artistClipId: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Model version (v6 recommended)
            playlistId: Inspiration playlist ID (from playlist_create)
            prompt: Optional extra style description
            personaId: Vox Persona mode (optional): with artistClipId + personaStyle="vox" to sing with a voice persona
            styleWeight: Style weight; higher sticks closer to tags
            audioWeight: Original-audio influence weight (for audio-based tasks)
            weirdnessConstraint: Creativity / weirdness; higher is bolder
            artistClipId: Reference clip ID for style
        """
        return self._submit(clean({"model": model, "playlistId": playlistId, "prompt": prompt, "personaId": personaId, "styleWeight": styleWeight, "audioWeight": audioWeight, "weirdnessConstraint": weirdnessConstraint, "artistClipId": artistClipId}, extra), request_options)

    def run(self, *, model: str, playlistId: str, prompt: Optional[str] = None, personaId: Optional[str] = None, styleWeight: Optional[float] = None, audioWeight: Optional[float] = None, weirdnessConstraint: Optional[float] = None, artistClipId: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Model version (v6 recommended)
            playlistId: Inspiration playlist ID (from playlist_create)
            prompt: Optional extra style description
            personaId: Vox Persona mode (optional): with artistClipId + personaStyle="vox" to sing with a voice persona
            styleWeight: Style weight; higher sticks closer to tags
            audioWeight: Original-audio influence weight (for audio-based tasks)
            weirdnessConstraint: Creativity / weirdness; higher is bolder
            artistClipId: Reference clip ID for style
        """
        return self._run(
            clean({"model": model, "playlistId": playlistId, "prompt": prompt, "personaId": personaId, "styleWeight": styleWeight, "audioWeight": audioWeight, "weirdnessConstraint": weirdnessConstraint, "artistClipId": artistClipId}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SunoLyrics(TaskCapability):
    """Suno — Generate Lyrics.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/lyrics", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="lyrics")

    def submit(self, *, prompt: str, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            prompt: Lyric theme description
        """
        return self._submit(clean({"prompt": prompt}, extra), request_options)

    def run(self, *, prompt: str, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            prompt: Lyric theme description
        """
        return self._run(
            clean({"prompt": prompt}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SunoMashup(TaskCapability):
    """Suno — Mashup Two Songs.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/mashup", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="mashup")

    def submit(self, *, model: str, mashupClipIds: List[Any], request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Model version (v6 recommended)
            mashupClipIds: The two clip IDs to mash up (exactly 2)
        """
        return self._submit(clean({"model": model, "mashupClipIds": mashupClipIds}, extra), request_options)

    def run(self, *, model: str, mashupClipIds: List[Any], request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Model version (v6 recommended)
            mashupClipIds: The two clip IDs to mash up (exactly 2)
        """
        return self._run(
            clean({"model": model, "mashupClipIds": mashupClipIds}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SunoMashupLyrics(TaskCapability):
    """Suno — Merge Two Lyrics.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/mashup-lyrics", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="mashupLyrics")

    def submit(self, *, lyricsA: str, lyricsB: str, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            lyricsA: First lyrics text
            lyricsB: Second lyrics text
        """
        return self._submit(clean({"lyricsA": lyricsA, "lyricsB": lyricsB}, extra), request_options)

    def run(self, *, lyricsA: str, lyricsB: str, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            lyricsA: First lyrics text
            lyricsB: Second lyrics text
        """
        return self._run(
            clean({"lyricsA": lyricsA, "lyricsB": lyricsB}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SunoMidi(TaskCapability):
    """Suno — MIDI Download.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/midi", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="mdi")

    def submit(self, *, clipId: str, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            clipId: Must be a clipId returned by gen_stem_all on your own account
        """
        return self._submit(clean({"clipId": clipId}, extra), request_options)

    def run(self, *, clipId: str, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            clipId: Must be a clipId returned by gen_stem_all on your own account
        """
        return self._run(
            clean({"clipId": clipId}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SunoPersona(TaskCapability):
    """Suno — Voice Persona.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/persona", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="persona")

    def submit(self, *, clipId: str, name: str, description: Optional[str] = None, is_public: Optional[bool] = None, persona_type: Optional[str] = None, vox_audio_id: Optional[str] = None, vocal_start_s: Optional[float] = None, vocal_end_s: Optional[float] = None, user_input_styles: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            clipId: Source clip ID providing the voice
            name: Persona name
            description: Persona description, e.g. "soulful R&B voice"
            is_public: Whether the persona is public, default false
            persona_type: Persona type, e.g. vox (voice)
            vox_audio_id: Vox audio ID (source for extracting the voice)
            vocal_start_s: Vocal segment start (seconds)
            vocal_end_s: Vocal segment end (seconds)
            user_input_styles: Style description, e.g. "soulful vocals, R&B, smooth harmonies"
        """
        return self._submit(clean({"clipId": clipId, "name": name, "description": description, "is_public": is_public, "persona_type": persona_type, "vox_audio_id": vox_audio_id, "vocal_start_s": vocal_start_s, "vocal_end_s": vocal_end_s, "user_input_styles": user_input_styles}, extra), request_options)

    def run(self, *, clipId: str, name: str, description: Optional[str] = None, is_public: Optional[bool] = None, persona_type: Optional[str] = None, vox_audio_id: Optional[str] = None, vocal_start_s: Optional[float] = None, vocal_end_s: Optional[float] = None, user_input_styles: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            clipId: Source clip ID providing the voice
            name: Persona name
            description: Persona description, e.g. "soulful R&B voice"
            is_public: Whether the persona is public, default false
            persona_type: Persona type, e.g. vox (voice)
            vox_audio_id: Vox audio ID (source for extracting the voice)
            vocal_start_s: Vocal segment start (seconds)
            vocal_end_s: Vocal segment end (seconds)
            user_input_styles: Style description, e.g. "soulful vocals, R&B, smooth harmonies"
        """
        return self._run(
            clean({"clipId": clipId, "name": name, "description": description, "is_public": is_public, "persona_type": persona_type, "vox_audio_id": vox_audio_id, "vocal_start_s": vocal_start_s, "vocal_end_s": vocal_end_s, "user_input_styles": user_input_styles}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SunoPlaylistCreate(TaskCapability):
    """Suno — Create Inspiration Playlist.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/playlist-create", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="playlist_create")

    def submit(self, *, clipIds: List[Any], name: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            clipIds: Inspiration clip IDs (1-4, same account; used as account anchor)
            name: Playlist name, default "Untitled"
        """
        return self._submit(clean({"clipIds": clipIds, "name": name}, extra), request_options)

    def run(self, *, clipIds: List[Any], name: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            clipIds: Inspiration clip IDs (1-4, same account; used as account anchor)
            name: Playlist name, default "Untitled"
        """
        return self._run(
            clean({"clipIds": clipIds, "name": name}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SunoRemaster(TaskCapability):
    """Suno — Remaster.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/remaster", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="remaster")

    def submit(self, *, clipId: str, modelName: str, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            clipId: ID of the clip to remaster
            modelName: chirp-carp (V5, recommended) / chirp-bass (V4.5+)
        """
        return self._submit(clean({"clipId": clipId, "modelName": modelName}, extra), request_options)

    def run(self, *, clipId: str, modelName: str, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            clipId: ID of the clip to remaster
            modelName: chirp-carp (V5, recommended) / chirp-bass (V4.5+)
        """
        return self._run(
            clean({"clipId": clipId, "modelName": modelName}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SunoReplaceAuto(TaskCapability):
    """Suno — Replace & Auto-merge.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/replace-auto", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="replace_auto")

    def submit(self, *, taskId: str, clipId: str, rangeStartS: float, rangeEndS: float, infillLyrics: str, tags: Optional[str] = None, title: Optional[str] = None, infillType: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            taskId: Task ID the source song belongs to — source: the taskId returned by the prior generation task (that response’s data.id)
            clipId: Source song clip ID to edit — source: a song id from that taskId’s result (becomes this edit’s edit_session_id)
            rangeStartS: Start second of the section to replace — source: chosen by you, must fall within the source track
            rangeEndS: End second of the section to replace — source: chosen by you, must be greater than rangeStartS
            infillLyrics: New lyrics for the replaced section — source: your input (echoed to result concat_history.infill_lyrics)
            tags: Style tags — source: your input, shapes the replaced section’s style (written to result metadata.tags)
            title: New song title — source: your input (echoed in data.param.title; the finished song.title may keep the original name)
            infillType: smart (default, smart stitching) / classic / fixed — source: your choice
        """
        return self._submit(clean({"taskId": taskId, "clipId": clipId, "rangeStartS": rangeStartS, "rangeEndS": rangeEndS, "infillLyrics": infillLyrics, "tags": tags, "title": title, "infillType": infillType}, extra), request_options)

    def run(self, *, taskId: str, clipId: str, rangeStartS: float, rangeEndS: float, infillLyrics: str, tags: Optional[str] = None, title: Optional[str] = None, infillType: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            taskId: Task ID the source song belongs to — source: the taskId returned by the prior generation task (that response’s data.id)
            clipId: Source song clip ID to edit — source: a song id from that taskId’s result (becomes this edit’s edit_session_id)
            rangeStartS: Start second of the section to replace — source: chosen by you, must fall within the source track
            rangeEndS: End second of the section to replace — source: chosen by you, must be greater than rangeStartS
            infillLyrics: New lyrics for the replaced section — source: your input (echoed to result concat_history.infill_lyrics)
            tags: Style tags — source: your input, shapes the replaced section’s style (written to result metadata.tags)
            title: New song title — source: your input (echoed in data.param.title; the finished song.title may keep the original name)
            infillType: smart (default, smart stitching) / classic / fixed — source: your choice
        """
        return self._run(
            clean({"taskId": taskId, "clipId": clipId, "rangeStartS": rangeStartS, "rangeEndS": rangeEndS, "infillLyrics": infillLyrics, "tags": tags, "title": title, "infillType": infillType}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SunoReplaceMerge(TaskCapability):
    """Suno — Merge Clips.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/replace-merge", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="replace_merge")

    def submit(self, *, clipId: str, editSessionId: str, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            clipId: Clip ID to merge
            editSessionId: Edit session ID (from a replace_section task)
        """
        return self._submit(clean({"clipId": clipId, "editSessionId": editSessionId}, extra), request_options)

    def run(self, *, clipId: str, editSessionId: str, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            clipId: Clip ID to merge
            editSessionId: Edit session ID (from a replace_section task)
        """
        return self._run(
            clean({"clipId": clipId, "editSessionId": editSessionId}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SunoReplaceSection(TaskCapability):
    """Suno — Replace Section.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/replace-section", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="replace_section")

    def submit(self, *, taskId: str, clipId: str, rangeStartS: float, rangeEndS: float, infillLyrics: str, tags: Optional[str] = None, title: Optional[str] = None, infillType: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            taskId: Task ID the source song belongs to
            clipId: Source song clip ID
            rangeStartS: Start second of the section to replace
            rangeEndS: End second of the section to replace
            infillLyrics: New lyrics for the replaced section
            tags: Style tags
            title: Song title
            infillType: smart (default) / classic / fixed
        """
        return self._submit(clean({"taskId": taskId, "clipId": clipId, "rangeStartS": rangeStartS, "rangeEndS": rangeEndS, "infillLyrics": infillLyrics, "tags": tags, "title": title, "infillType": infillType}, extra), request_options)

    def run(self, *, taskId: str, clipId: str, rangeStartS: float, rangeEndS: float, infillLyrics: str, tags: Optional[str] = None, title: Optional[str] = None, infillType: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            taskId: Task ID the source song belongs to
            clipId: Source song clip ID
            rangeStartS: Start second of the section to replace
            rangeEndS: End second of the section to replace
            infillLyrics: New lyrics for the replaced section
            tags: Style tags
            title: Song title
            infillType: smart (default) / classic / fixed
        """
        return self._run(
            clean({"taskId": taskId, "clipId": clipId, "rangeStartS": rangeStartS, "rangeEndS": rangeEndS, "infillLyrics": infillLyrics, "tags": tags, "title": title, "infillType": infillType}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SunoSample(TaskCapability):
    """Suno — Sample.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/sample", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="sample")

    def submit(self, *, model: str, clipId: str, rangeStartS: float, rangeEndS: float, styleWeight: Optional[float] = None, audioWeight: Optional[float] = None, weirdnessConstraint: Optional[float] = None, personaId: Optional[str] = None, artistClipId: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Model version (v6 recommended)
            clipId: Source clip ID
            rangeStartS: Sample start second
            rangeEndS: Sample end second
            styleWeight: Style weight; higher sticks closer to tags
            audioWeight: Original-audio influence weight (for audio-based tasks)
            weirdnessConstraint: Creativity / weirdness; higher is bolder
            personaId: Voice persona ID (sing with a persona)
            artistClipId: Reference clip ID for style
        """
        return self._submit(clean({"model": model, "clipId": clipId, "rangeStartS": rangeStartS, "rangeEndS": rangeEndS, "styleWeight": styleWeight, "audioWeight": audioWeight, "weirdnessConstraint": weirdnessConstraint, "personaId": personaId, "artistClipId": artistClipId}, extra), request_options)

    def run(self, *, model: str, clipId: str, rangeStartS: float, rangeEndS: float, styleWeight: Optional[float] = None, audioWeight: Optional[float] = None, weirdnessConstraint: Optional[float] = None, personaId: Optional[str] = None, artistClipId: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Model version (v6 recommended)
            clipId: Source clip ID
            rangeStartS: Sample start second
            rangeEndS: Sample end second
            styleWeight: Style weight; higher sticks closer to tags
            audioWeight: Original-audio influence weight (for audio-based tasks)
            weirdnessConstraint: Creativity / weirdness; higher is bolder
            personaId: Voice persona ID (sing with a persona)
            artistClipId: Reference clip ID for style
        """
        return self._run(
            clean({"model": model, "clipId": clipId, "rangeStartS": rangeStartS, "rangeEndS": rangeEndS, "styleWeight": styleWeight, "audioWeight": audioWeight, "weirdnessConstraint": weirdnessConstraint, "personaId": personaId, "artistClipId": artistClipId}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SunoSound(TaskCapability):
    """Suno — Generate Sound Effect.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/sound", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="sound")

    def submit(self, *, model: str, sound: Dict[str, Any], request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Model version (v6 recommended)
            sound: Sound object with sub-fields description / type / key / bpm (see below)
        """
        return self._submit(clean({"model": model, "sound": sound}, extra), request_options)

    def run(self, *, model: str, sound: Dict[str, Any], request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Model version (v6 recommended)
            sound: Sound object with sub-fields description / type / key / bpm (see below)
        """
        return self._run(
            clean({"model": model, "sound": sound}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SunoUpload(TaskCapability):
    """Suno — Upload Audio.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/upload", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="upload")

    def submit(self, *, audioUrl: str, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            audioUrl: Downloadable audio URL
        """
        return self._submit(clean({"audioUrl": audioUrl}, extra), request_options)

    def run(self, *, audioUrl: str, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            audioUrl: Downloadable audio URL
        """
        return self._run(
            clean({"audioUrl": audioUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SunoUploadCover(TaskCapability):
    """Suno — Cover Uploaded Audio.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/upload-cover", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="upload_cover")

    def submit(self, *, model: str, audioUrl: str, customMode: Optional[bool] = None, prompt: Optional[str] = None, tags: Optional[str] = None, title: Optional[str] = None, vocalGender: Optional[Literal["m", "f"]] = None, makeInstrumental: Optional[bool] = None, styleWeight: Optional[float] = None, audioWeight: Optional[float] = None, weirdnessConstraint: Optional[float] = None, personaId: Optional[str] = None, artistClipId: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Model version (v6 recommended)
            audioUrl: Downloadable URL of your uploaded audio
            customMode: Custom mode: when true, prompt is exact lyrics; when false, a style description
            prompt: Style / rework description, e.g. "make it a female reggae voice"
            tags: Target style tags, e.g. Hip-Hop/Rap, Happy
            title: Song title
            vocalGender: Vocal gender: m (male) / f (female)
            makeInstrumental: Instrumental only (no vocals), default false
            styleWeight: Style weight; higher sticks closer to tags
            audioWeight: Original-audio influence weight (for audio-based tasks)
            weirdnessConstraint: Creativity / weirdness; higher is bolder
            personaId: Voice persona ID (sing with a persona)
            artistClipId: Reference clip ID for style
        """
        return self._submit(clean({"model": model, "audioUrl": audioUrl, "customMode": customMode, "prompt": prompt, "tags": tags, "title": title, "vocalGender": vocalGender, "makeInstrumental": makeInstrumental, "styleWeight": styleWeight, "audioWeight": audioWeight, "weirdnessConstraint": weirdnessConstraint, "personaId": personaId, "artistClipId": artistClipId}, extra), request_options)

    def run(self, *, model: str, audioUrl: str, customMode: Optional[bool] = None, prompt: Optional[str] = None, tags: Optional[str] = None, title: Optional[str] = None, vocalGender: Optional[Literal["m", "f"]] = None, makeInstrumental: Optional[bool] = None, styleWeight: Optional[float] = None, audioWeight: Optional[float] = None, weirdnessConstraint: Optional[float] = None, personaId: Optional[str] = None, artistClipId: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Model version (v6 recommended)
            audioUrl: Downloadable URL of your uploaded audio
            customMode: Custom mode: when true, prompt is exact lyrics; when false, a style description
            prompt: Style / rework description, e.g. "make it a female reggae voice"
            tags: Target style tags, e.g. Hip-Hop/Rap, Happy
            title: Song title
            vocalGender: Vocal gender: m (male) / f (female)
            makeInstrumental: Instrumental only (no vocals), default false
            styleWeight: Style weight; higher sticks closer to tags
            audioWeight: Original-audio influence weight (for audio-based tasks)
            weirdnessConstraint: Creativity / weirdness; higher is bolder
            personaId: Voice persona ID (sing with a persona)
            artistClipId: Reference clip ID for style
        """
        return self._run(
            clean({"model": model, "audioUrl": audioUrl, "customMode": customMode, "prompt": prompt, "tags": tags, "title": title, "vocalGender": vocalGender, "makeInstrumental": makeInstrumental, "styleWeight": styleWeight, "audioWeight": audioWeight, "weirdnessConstraint": weirdnessConstraint, "personaId": personaId, "artistClipId": artistClipId}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SunoUploadExtend(TaskCapability):
    """Suno — Extend Uploaded Audio.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/upload-extend", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="upload_extend")

    def submit(self, *, model: str, audioUrl: str, continueAt: Optional[float] = None, customMode: Optional[bool] = None, prompt: Optional[str] = None, tags: Optional[str] = None, negativeTags: Optional[Union[str, List[Any]]] = None, title: Optional[str] = None, makeInstrumental: Optional[bool] = None, styleWeight: Optional[float] = None, audioWeight: Optional[float] = None, weirdnessConstraint: Optional[float] = None, personaId: Optional[str] = None, artistClipId: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Model version (v6 recommended)
            audioUrl: Downloadable URL of your uploaded audio
            continueAt: Second in the uploaded audio to continue from
            customMode: Custom mode: when true, prompt is exact lyrics; when false, a style description
            prompt: Style description or lyrics (depends on customMode)
            tags: Style tags, e.g. Happy, Party
            negativeTags: Style tags to exclude
            title: Song title
            makeInstrumental: Instrumental only (no vocals), default false
            styleWeight: Style weight; higher sticks closer to tags
            audioWeight: Original-audio influence weight (for audio-based tasks)
            weirdnessConstraint: Creativity / weirdness; higher is bolder
            personaId: Voice persona ID (sing with a persona)
            artistClipId: Reference clip ID for style
        """
        return self._submit(clean({"model": model, "audioUrl": audioUrl, "continueAt": continueAt, "customMode": customMode, "prompt": prompt, "tags": tags, "negativeTags": negativeTags, "title": title, "makeInstrumental": makeInstrumental, "styleWeight": styleWeight, "audioWeight": audioWeight, "weirdnessConstraint": weirdnessConstraint, "personaId": personaId, "artistClipId": artistClipId}, extra), request_options)

    def run(self, *, model: str, audioUrl: str, continueAt: Optional[float] = None, customMode: Optional[bool] = None, prompt: Optional[str] = None, tags: Optional[str] = None, negativeTags: Optional[Union[str, List[Any]]] = None, title: Optional[str] = None, makeInstrumental: Optional[bool] = None, styleWeight: Optional[float] = None, audioWeight: Optional[float] = None, weirdnessConstraint: Optional[float] = None, personaId: Optional[str] = None, artistClipId: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Model version (v6 recommended)
            audioUrl: Downloadable URL of your uploaded audio
            continueAt: Second in the uploaded audio to continue from
            customMode: Custom mode: when true, prompt is exact lyrics; when false, a style description
            prompt: Style description or lyrics (depends on customMode)
            tags: Style tags, e.g. Happy, Party
            negativeTags: Style tags to exclude
            title: Song title
            makeInstrumental: Instrumental only (no vocals), default false
            styleWeight: Style weight; higher sticks closer to tags
            audioWeight: Original-audio influence weight (for audio-based tasks)
            weirdnessConstraint: Creativity / weirdness; higher is bolder
            personaId: Voice persona ID (sing with a persona)
            artistClipId: Reference clip ID for style
        """
        return self._run(
            clean({"model": model, "audioUrl": audioUrl, "continueAt": continueAt, "customMode": customMode, "prompt": prompt, "tags": tags, "negativeTags": negativeTags, "title": title, "makeInstrumental": makeInstrumental, "styleWeight": styleWeight, "audioWeight": audioWeight, "weirdnessConstraint": weirdnessConstraint, "personaId": personaId, "artistClipId": artistClipId}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SunoUpsampleTags(TaskCapability):
    """Suno — Enhance Tags.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/upsample-tags", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="upsample_tags")

    def submit(self, *, prompt: str, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            prompt: Style tags/description to enhance
        """
        return self._submit(clean({"prompt": prompt}, extra), request_options)

    def run(self, *, prompt: str, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            prompt: Style tags/description to enhance
        """
        return self._run(
            clean({"prompt": prompt}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SunoUseStylesLyrics(TaskCapability):
    """Suno — Reuse Style with New Lyrics.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/use-styles-lyrics", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="use_styles_lyrics")

    def submit(self, *, model: str, clipId: str, prompt: str, styleWeight: Optional[float] = None, audioWeight: Optional[float] = None, weirdnessConstraint: Optional[float] = None, personaId: Optional[str] = None, artistClipId: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Model version (v6 recommended)
            clipId: Source clip ID providing the style
            prompt: New lyrics
            styleWeight: Style weight; higher sticks closer to tags
            audioWeight: Original-audio influence weight (for audio-based tasks)
            weirdnessConstraint: Creativity / weirdness; higher is bolder
            personaId: Voice persona ID (sing with a persona)
            artistClipId: Reference clip ID for style
        """
        return self._submit(clean({"model": model, "clipId": clipId, "prompt": prompt, "styleWeight": styleWeight, "audioWeight": audioWeight, "weirdnessConstraint": weirdnessConstraint, "personaId": personaId, "artistClipId": artistClipId}, extra), request_options)

    def run(self, *, model: str, clipId: str, prompt: str, styleWeight: Optional[float] = None, audioWeight: Optional[float] = None, weirdnessConstraint: Optional[float] = None, personaId: Optional[str] = None, artistClipId: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Model version (v6 recommended)
            clipId: Source clip ID providing the style
            prompt: New lyrics
            styleWeight: Style weight; higher sticks closer to tags
            audioWeight: Original-audio influence weight (for audio-based tasks)
            weirdnessConstraint: Creativity / weirdness; higher is bolder
            personaId: Voice persona ID (sing with a persona)
            artistClipId: Reference clip ID for style
        """
        return self._run(
            clean({"model": model, "clipId": clipId, "prompt": prompt, "styleWeight": styleWeight, "audioWeight": audioWeight, "weirdnessConstraint": weirdnessConstraint, "personaId": personaId, "artistClipId": artistClipId}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SunoVideoStandalone(TaskCapability):
    """Suno — Standalone Video.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/video-standalone", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="videoStandaloneGenerate")

    def submit(self, *, prompt: str, duration: Optional[int] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            prompt: Video scene description
            duration: Duration (sec), 5-30, default 5
        """
        return self._submit(clean({"prompt": prompt, "duration": duration}, extra), request_options)

    def run(self, *, prompt: str, duration: Optional[int] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            prompt: Video scene description
            duration: Duration (sec), 5-30, default 5
        """
        return self._run(
            clean({"prompt": prompt, "duration": duration}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SunoVoicePersonaComplete(TaskCapability):
    """Suno — Voice Persona ②: Complete.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/voice-persona-complete", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="voicePersona_complete")

    def submit(self, *, taskId: str, verificationAudioUrl: str, name: str, description: Optional[str] = None, isPublic: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            taskId: Session taskId returned by voicePersona_init
            verificationAudioUrl: URL of the recording reading the verification phrase
            name: Persona name
            description: Persona description (optional)
            isPublic: Whether the persona is public, default false
        """
        return self._submit(clean({"taskId": taskId, "verificationAudioUrl": verificationAudioUrl, "name": name, "description": description, "isPublic": isPublic}, extra), request_options)

    def run(self, *, taskId: str, verificationAudioUrl: str, name: str, description: Optional[str] = None, isPublic: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            taskId: Session taskId returned by voicePersona_init
            verificationAudioUrl: URL of the recording reading the verification phrase
            name: Persona name
            description: Persona description (optional)
            isPublic: Whether the persona is public, default false
        """
        return self._run(
            clean({"taskId": taskId, "verificationAudioUrl": verificationAudioUrl, "name": name, "description": description, "isPublic": isPublic}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class SunoVoicePersonaInit(TaskCapability):
    """Suno — Voice Persona ①: Init.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/voice-persona-init", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="voicePersona_init")

    def submit(self, *, voiceAudioUrl: str, language: str, vocalStartS: Optional[float] = None, vocalEndS: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            voiceAudioUrl: Downloadable URL of your voice audio (WAV/MP3)
            language: Verification-phrase language: zh/en/ja/ko/es/fr/de/pt/ru/hi
            vocalStartS: Vocal extraction start second, default 0
            vocalEndS: Vocal extraction end second, default auto-detected
        """
        return self._submit(clean({"voiceAudioUrl": voiceAudioUrl, "language": language, "vocalStartS": vocalStartS, "vocalEndS": vocalEndS}, extra), request_options)

    def run(self, *, voiceAudioUrl: str, language: str, vocalStartS: Optional[float] = None, vocalEndS: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            voiceAudioUrl: Downloadable URL of your voice audio (WAV/MP3)
            language: Verification-phrase language: zh/en/ja/ko/es/fr/de/pt/ru/hi
            vocalStartS: Vocal extraction start second, default 0
            vocalEndS: Vocal extraction end second, default auto-detected
        """
        return self._run(
            clean({"voiceAudioUrl": voiceAudioUrl, "language": language, "vocalStartS": vocalStartS, "vocalEndS": vocalEndS}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class TtsSynthesize(DirectCapability):
    """Text to speech.

    ``POST /v1/tts``
    """

    D = Descriptor(id="tts/synthesize", mode="sync", method="POST", path="/v1/tts", content_type="application/json")

    def run(self, *, text: Optional[str] = None, segments: Optional[List[Any]] = None, voice: Optional[str] = None, format: Optional[str] = None, rate: Optional[str] = None, pitch: Optional[str] = None, volume: Optional[str] = None, subtitle: Optional[bool] = None, model: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Any:
        """Send the request and return the result directly (no polling).

        Args:
            text: Text to synthesize (long text is auto-segmented and stitched); up to ~256KB. Mutually exclusive with segments
            segments: Per-sentence rate / pitch / volume — see “Per-sentence control”. Mutually exclusive with text, max 200 segments
            voice: Voice — use a shortName from GET /v1/tts/voices; if set it must be a supported voice
            format: Output format: mp3 (default) / mp3-high / webm (web playback, max 2000 chars per request) — see “Output formats”
            rate: Rate: x-slow / slow / medium / fast / x-fast / default, or percentage +40% / -20%, or a multiplier like 1.0
            pitch: Pitch: x-low ~ x-high / default, or a signed offset +2st / -5Hz / +10%, or an absolute value like 150Hz
            volume: Volume: silent / x-soft / soft / medium / loud / x-loud / default, or +20% / +6dB / 0–100
            subtitle: Also return an SRT subtitle strictly aligned to the audio — see “Subtitles”. No extra charge
            model: Omit (or edge) for the default channel described in this table; set a Qwen model id to switch — its params are in the “Qwen models” tab. Case-sensitive
        """
        return self._run(clean({"text": text, "segments": segments, "voice": voice, "format": format, "rate": rate, "pitch": pitch, "volume": volume, "subtitle": subtitle, "model": model}, extra), request_options)


class VeoFast(TaskCapability):
    """Google Veo — Text to Video (Fast).

    ``POST /api/octoway/generator/veo``
    """

    D = Descriptor(id="veo/fast", mode="async", method="POST", path="/api/octoway/generator/veo", query_path="/api/octoway/info/veo?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: str, aspectRatio: Optional[str] = None, duration: Optional[int] = None, hd: Optional[bool] = None, enableTranslation: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: veo-3.1-fast
            prompt: Video description
            aspectRatio: Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (each maps to a fixed resolution; see the size table; resolution auto-selected, no extra charge)
            duration: Duration (sec) 4 / 6 / 8, default 6
            hd: 720P by default; true outputs 1080P (extra +20)
            enableTranslation: Translate the prompt, default false
        """
        return self._submit(clean({"model": model, "prompt": prompt, "aspectRatio": aspectRatio, "duration": duration, "hd": hd, "enableTranslation": enableTranslation}, extra), request_options)

    def run(self, *, model: str, prompt: str, aspectRatio: Optional[str] = None, duration: Optional[int] = None, hd: Optional[bool] = None, enableTranslation: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: veo-3.1-fast
            prompt: Video description
            aspectRatio: Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (each maps to a fixed resolution; see the size table; resolution auto-selected, no extra charge)
            duration: Duration (sec) 4 / 6 / 8, default 6
            hd: 720P by default; true outputs 1080P (extra +20)
            enableTranslation: Translate the prompt, default false
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "aspectRatio": aspectRatio, "duration": duration, "hd": hd, "enableTranslation": enableTranslation}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class VeoFrames(TaskCapability):
    """Google Veo — First/Last Frame Video.

    ``POST /api/octoway/generator/veo``
    """

    D = Descriptor(id="veo/frames", mode="async", method="POST", path="/api/octoway/generator/veo", query_path="/api/octoway/info/veo?id={id}", content_type="application/json")

    def submit(self, *, model: str, firstFrameUrl: str, lastFrameUrl: str, prompt: Optional[str] = None, duration: Optional[int] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: veo-3.1 / veo-3.1-fast
            firstFrameUrl: First frame image URL
            lastFrameUrl: Last frame image URL
            prompt: Transition description
            duration: Duration (sec) 4 / 6 / 8
        """
        return self._submit(clean({"model": model, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "prompt": prompt, "duration": duration}, extra), request_options)

    def run(self, *, model: str, firstFrameUrl: str, lastFrameUrl: str, prompt: Optional[str] = None, duration: Optional[int] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: veo-3.1 / veo-3.1-fast
            firstFrameUrl: First frame image URL
            lastFrameUrl: Last frame image URL
            prompt: Transition description
            duration: Duration (sec) 4 / 6 / 8
        """
        return self._run(
            clean({"model": model, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "prompt": prompt, "duration": duration}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class VeoImageToVideo(TaskCapability):
    """Google Veo — Image to Video.

    ``POST /api/octoway/generator/veo``
    """

    D = Descriptor(id="veo/image-to-video", mode="async", method="POST", path="/api/octoway/generator/veo", query_path="/api/octoway/info/veo?id={id}", content_type="application/json")

    def submit(self, *, model: str, imageUrls: List[str], prompt: Optional[str] = None, aspectRatio: Optional[str] = None, duration: Optional[int] = None, enableTranslation: Optional[bool] = None, enableExtendImg: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: veo-3.1-standard
            imageUrls: Input images (required)
            prompt: Video description
            aspectRatio: Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (each maps to a fixed resolution; see the size table; resolution auto-selected, no extra charge)
            duration: Duration (sec) 4 / 6 / 8, default 6
            enableTranslation: Translate the prompt, default false
            enableExtendImg: Extend the input image, default false
        """
        return self._submit(clean({"model": model, "imageUrls": imageUrls, "prompt": prompt, "aspectRatio": aspectRatio, "duration": duration, "enableTranslation": enableTranslation, "enableExtendImg": enableExtendImg}, extra), request_options)

    def run(self, *, model: str, imageUrls: List[str], prompt: Optional[str] = None, aspectRatio: Optional[str] = None, duration: Optional[int] = None, enableTranslation: Optional[bool] = None, enableExtendImg: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: veo-3.1-standard
            imageUrls: Input images (required)
            prompt: Video description
            aspectRatio: Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (each maps to a fixed resolution; see the size table; resolution auto-selected, no extra charge)
            duration: Duration (sec) 4 / 6 / 8, default 6
            enableTranslation: Translate the prompt, default false
            enableExtendImg: Extend the input image, default false
        """
        return self._run(
            clean({"model": model, "imageUrls": imageUrls, "prompt": prompt, "aspectRatio": aspectRatio, "duration": duration, "enableTranslation": enableTranslation, "enableExtendImg": enableExtendImg}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class VeoTextToVideo(TaskCapability):
    """Google Veo — Text to Video (Standard).

    ``POST /api/octoway/generator/veo``
    """

    D = Descriptor(id="veo/text-to-video", mode="async", method="POST", path="/api/octoway/generator/veo", query_path="/api/octoway/info/veo?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: str, aspectRatio: Optional[str] = None, duration: Optional[int] = None, hd: Optional[bool] = None, enableTranslation: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: veo-3.1
            prompt: Video description
            aspectRatio: Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (each maps to a fixed resolution; see the size table; resolution auto-selected, no extra charge)
            duration: Duration (sec) 4 / 6 / 8, default 6
            hd: 1080P output (extra +20)
            enableTranslation: Translate the prompt, default false
        """
        return self._submit(clean({"model": model, "prompt": prompt, "aspectRatio": aspectRatio, "duration": duration, "hd": hd, "enableTranslation": enableTranslation}, extra), request_options)

    def run(self, *, model: str, prompt: str, aspectRatio: Optional[str] = None, duration: Optional[int] = None, hd: Optional[bool] = None, enableTranslation: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: veo-3.1
            prompt: Video description
            aspectRatio: Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (each maps to a fixed resolution; see the size table; resolution auto-selected, no extra charge)
            duration: Duration (sec) 4 / 6 / 8, default 6
            hd: 1080P output (extra +20)
            enableTranslation: Translate the prompt, default false
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "aspectRatio": aspectRatio, "duration": duration, "hd": hd, "enableTranslation": enableTranslation}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class ViduImageImageToImage(TaskCapability):
    """Vidu Image — Reference to Image.

    ``POST /api/octoway/generator/vidu``
    """

    D = Descriptor(id="vidu-image/image-to-image", mode="async", method="POST", path="/api/octoway/generator/vidu", query_path="/api/octoway/info/vidu?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: Optional[str] = None, imageUrls: List[Any], resolution: Optional[str] = None, aspectRatio: Optional[str] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: vidu-image-q2
            prompt: Image description (optional)
            imageUrls: Reference image URL array (publicly reachable); limit per the table
            resolution: 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by vidu-image-q2 (others use the default output and reject it)
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return self._submit(clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "resolution": resolution, "aspectRatio": aspectRatio, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options)

    def run(self, *, model: str, prompt: Optional[str] = None, imageUrls: List[Any], resolution: Optional[str] = None, aspectRatio: Optional[str] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: vidu-image-q2
            prompt: Image description (optional)
            imageUrls: Reference image URL array (publicly reachable); limit per the table
            resolution: 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by vidu-image-q2 (others use the default output and reject it)
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "resolution": resolution, "aspectRatio": aspectRatio, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class ViduImageTextToImage(TaskCapability):
    """Vidu Image — Text to Image.

    ``POST /api/octoway/generator/vidu``
    """

    D = Descriptor(id="vidu-image/text-to-image", mode="async", method="POST", path="/api/octoway/generator/vidu", query_path="/api/octoway/info/vidu?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: str, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: vidu-image-q2
            prompt: Image description
            resolution: 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by vidu-image-q2 (others use the default output and reject it)
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return self._submit(clean({"model": model, "prompt": prompt, "resolution": resolution, "aspectRatio": aspectRatio, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options)

    def run(self, *, model: str, prompt: str, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: vidu-image-q2
            prompt: Image description
            resolution: 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by vidu-image-q2 (others use the default output and reject it)
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "resolution": resolution, "aspectRatio": aspectRatio, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class ViduImageToVideo(TaskCapability):
    """Vidu — Image / First-Last Frame Video.

    ``POST /api/octoway/generator/vidu``
    """

    D = Descriptor(id="vidu/image-to-video", mode="async", method="POST", path="/api/octoway/generator/vidu", query_path="/api/octoway/info/vidu?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: Optional[str] = None, firstFrameUrl: str, lastFrameUrl: Optional[str] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: vidu-q4-preview / vidu-q3-pro / vidu-q3-turbo / vidu-q2-pro / vidu-q2-turbo (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            firstFrameUrl: First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls
            lastFrameUrl: Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return self._submit(clean({"model": model, "prompt": prompt, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options)

    def run(self, *, model: str, prompt: Optional[str] = None, firstFrameUrl: str, lastFrameUrl: Optional[str] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: vidu-q4-preview / vidu-q3-pro / vidu-q3-turbo / vidu-q2-pro / vidu-q2-turbo (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            firstFrameUrl: First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls
            lastFrameUrl: Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class ViduReferenceToVideo(TaskCapability):
    """Vidu — Reference to Video.

    ``POST /api/octoway/generator/vidu``
    """

    D = Descriptor(id="vidu/reference-to-video", mode="async", method="POST", path="/api/octoway/generator/vidu", query_path="/api/octoway/info/vidu?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[Any]] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: vidu-q4-preview / vidu-q3 / vidu-q3-turbo / vidu-q3-mix / vidu-q3-ad / vidu-q3-drama / vidu-q2 / vidu-q2-pro (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            imageUrls: Reference image URL array (≤7, publicly reachable); send at least one of imageUrls / videoUrls
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio, e.g. 16:9 / 9:16 / 1:1
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return self._submit(clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options)

    def run(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[Any]] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: vidu-q4-preview / vidu-q3 / vidu-q3-turbo / vidu-q3-mix / vidu-q3-ad / vidu-q3-drama / vidu-q2 / vidu-q2-pro (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            imageUrls: Reference image URL array (≤7, publicly reachable); send at least one of imageUrls / videoUrls
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio, e.g. 16:9 / 9:16 / 1:1
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class ViduTextToVideo(TaskCapability):
    """Vidu — Text to Video.

    ``POST /api/octoway/generator/vidu``
    """

    D = Descriptor(id="vidu/text-to-video", mode="async", method="POST", path="/api/octoway/generator/vidu", query_path="/api/octoway/info/vidu?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: str, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: vidu-q3-pro / vidu-q3-turbo / vidu-q2 (see the sub-model table below)
            prompt: Video description (required for text-to-video)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio, e.g. 16:9 / 9:16 / 1:1
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return self._submit(clean({"model": model, "prompt": prompt, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options)

    def run(self, *, model: str, prompt: str, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: vidu-q3-pro / vidu-q3-turbo / vidu-q2 (see the sub-model table below)
            prompt: Video description (required for text-to-video)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio, e.g. 16:9 / 9:16 / 1:1
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class ViralCloneMotion(TaskCapability):
    """Viral Clone — Motion clone.

    ``POST /api/octoway/generator/viralclone``
    """

    D = Descriptor(id="viral-clone/motion", mode="async", method="POST", path="/api/octoway/generator/viralclone", query_path="/api/octoway/info/viralclone?id={id}", content_type="application/json")

    def submit(self, *, model: str, cloneMode: Optional[str] = None, videoUrls: List[str], duration: float, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, prompt: Optional[str] = None, imageUrls: Optional[List[str]] = None, productName: Optional[str] = None, productDescription: Optional[str] = None, personaImages: Optional[List[str]] = None, personaGender: Optional[str] = None, personaAge: Optional[str] = None, personaEthnicity: Optional[str] = None, personaBodyType: Optional[str] = None, outfitUrls: Optional[List[str]] = None, backgroundUrls: Optional[List[str]] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: viral-clone-flash (advanced) / viral-clone-pro (pro)
            cloneMode: Clone type; motion on this page (defaults to script when omitted)
            videoUrls: Viral reference video URL, exactly 1 (must be publicly accessible)
            duration: Use the reference video length (seconds, rounded up): the result follows the reference video; this is used for billing only. flash ≤15, pro ≤30
            resolution: 720P (default) / 1080P
            aspectRatio: 9:16 / 16:9 / 3:4 / 4:3 / 1:1 / 21:9; pro also accepts adaptive (match the reference video). Omit to auto-pick 9:16 or 16:9 from the reference video
            prompt: Extra requirements (optional), e.g. scene, mood, selling points
            imageUrls: Product image URLs (optional, ≤10); omit for non-commerce videos
            productName: Product name (optional)
            productDescription: Selling-point description (optional)
            personaImages: Person reference images (optional, ≤10) to set the on-screen person
            personaGender: Model gender: male / female / any
            personaAge: Age group: teenager / youth / middle_aged / senior
            personaEthnicity: Appearance: caucasian / asian / latino / african / middle_eastern
            personaBodyType: Body type: slim / standard / athletic / chubby
            outfitUrls: Outfit reference images (motion clone only, ≤10). With several outfits they are applied in order as the reference video cuts between shots
            backgroundUrls: Background / scene reference images (motion clone only, ≤10)
        """
        return self._submit(clean({"model": model, "cloneMode": cloneMode, "videoUrls": videoUrls, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "prompt": prompt, "imageUrls": imageUrls, "productName": productName, "productDescription": productDescription, "personaImages": personaImages, "personaGender": personaGender, "personaAge": personaAge, "personaEthnicity": personaEthnicity, "personaBodyType": personaBodyType, "outfitUrls": outfitUrls, "backgroundUrls": backgroundUrls}, extra), request_options)

    def run(self, *, model: str, cloneMode: Optional[str] = None, videoUrls: List[str], duration: float, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, prompt: Optional[str] = None, imageUrls: Optional[List[str]] = None, productName: Optional[str] = None, productDescription: Optional[str] = None, personaImages: Optional[List[str]] = None, personaGender: Optional[str] = None, personaAge: Optional[str] = None, personaEthnicity: Optional[str] = None, personaBodyType: Optional[str] = None, outfitUrls: Optional[List[str]] = None, backgroundUrls: Optional[List[str]] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: viral-clone-flash (advanced) / viral-clone-pro (pro)
            cloneMode: Clone type; motion on this page (defaults to script when omitted)
            videoUrls: Viral reference video URL, exactly 1 (must be publicly accessible)
            duration: Use the reference video length (seconds, rounded up): the result follows the reference video; this is used for billing only. flash ≤15, pro ≤30
            resolution: 720P (default) / 1080P
            aspectRatio: 9:16 / 16:9 / 3:4 / 4:3 / 1:1 / 21:9; pro also accepts adaptive (match the reference video). Omit to auto-pick 9:16 or 16:9 from the reference video
            prompt: Extra requirements (optional), e.g. scene, mood, selling points
            imageUrls: Product image URLs (optional, ≤10); omit for non-commerce videos
            productName: Product name (optional)
            productDescription: Selling-point description (optional)
            personaImages: Person reference images (optional, ≤10) to set the on-screen person
            personaGender: Model gender: male / female / any
            personaAge: Age group: teenager / youth / middle_aged / senior
            personaEthnicity: Appearance: caucasian / asian / latino / african / middle_eastern
            personaBodyType: Body type: slim / standard / athletic / chubby
            outfitUrls: Outfit reference images (motion clone only, ≤10). With several outfits they are applied in order as the reference video cuts between shots
            backgroundUrls: Background / scene reference images (motion clone only, ≤10)
        """
        return self._run(
            clean({"model": model, "cloneMode": cloneMode, "videoUrls": videoUrls, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "prompt": prompt, "imageUrls": imageUrls, "productName": productName, "productDescription": productDescription, "personaImages": personaImages, "personaGender": personaGender, "personaAge": personaAge, "personaEthnicity": personaEthnicity, "personaBodyType": personaBodyType, "outfitUrls": outfitUrls, "backgroundUrls": backgroundUrls}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class ViralCloneScript(TaskCapability):
    """Viral Clone — Script clone.

    ``POST /api/octoway/generator/viralclone``
    """

    D = Descriptor(id="viral-clone/script", mode="async", method="POST", path="/api/octoway/generator/viralclone", query_path="/api/octoway/info/viralclone?id={id}", content_type="application/json")

    def submit(self, *, model: str, cloneMode: Optional[str] = None, videoUrls: List[str], imageUrls: List[str], duration: float, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, prompt: Optional[str] = None, productName: Optional[str] = None, productDescription: Optional[str] = None, personaImages: Optional[List[str]] = None, personaGender: Optional[str] = None, personaAge: Optional[str] = None, personaEthnicity: Optional[str] = None, personaBodyType: Optional[str] = None, language: Optional[str] = None, market: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: viral-clone-flash (advanced) / viral-clone-pro (pro)
            cloneMode: Clone type; script on this page (defaults to script when omitted)
            videoUrls: Viral reference video URL, exactly 1 (must be publicly accessible)
            imageUrls: Product image URLs, 1-10 images
            duration: Output length in seconds: flash 2-15, pro 4-30. Also the billed seconds
            resolution: 720P (default) / 1080P
            aspectRatio: 9:16 / 16:9 / 3:4 / 4:3 / 1:1 / 21:9; pro also accepts adaptive (match the reference video). Omit to auto-pick 9:16 or 16:9 from the reference video
            prompt: Extra requirements (optional), e.g. scene, mood, selling points
            productName: Product name (optional)
            productDescription: Selling-point description (optional)
            personaImages: Person reference images (optional, ≤10) to set the on-screen person
            personaGender: Model gender: male / female / any
            personaAge: Age group: teenager / youth / middle_aged / senior
            personaEthnicity: Appearance: caucasian / asian / latino / african / middle_eastern
            personaBodyType: Body type: slim / standard / athletic / chubby
            language: Voice-over language (script clone only): zh / en / ja / ko / es / pt / de / fr / it / pl / instrumental (no voice-over)
            market: Target market (script clone only), affects localization: north_america / europe / china / japan / korea / sea / brazil
        """
        return self._submit(clean({"model": model, "cloneMode": cloneMode, "videoUrls": videoUrls, "imageUrls": imageUrls, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "prompt": prompt, "productName": productName, "productDescription": productDescription, "personaImages": personaImages, "personaGender": personaGender, "personaAge": personaAge, "personaEthnicity": personaEthnicity, "personaBodyType": personaBodyType, "language": language, "market": market}, extra), request_options)

    def run(self, *, model: str, cloneMode: Optional[str] = None, videoUrls: List[str], imageUrls: List[str], duration: float, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, prompt: Optional[str] = None, productName: Optional[str] = None, productDescription: Optional[str] = None, personaImages: Optional[List[str]] = None, personaGender: Optional[str] = None, personaAge: Optional[str] = None, personaEthnicity: Optional[str] = None, personaBodyType: Optional[str] = None, language: Optional[str] = None, market: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: viral-clone-flash (advanced) / viral-clone-pro (pro)
            cloneMode: Clone type; script on this page (defaults to script when omitted)
            videoUrls: Viral reference video URL, exactly 1 (must be publicly accessible)
            imageUrls: Product image URLs, 1-10 images
            duration: Output length in seconds: flash 2-15, pro 4-30. Also the billed seconds
            resolution: 720P (default) / 1080P
            aspectRatio: 9:16 / 16:9 / 3:4 / 4:3 / 1:1 / 21:9; pro also accepts adaptive (match the reference video). Omit to auto-pick 9:16 or 16:9 from the reference video
            prompt: Extra requirements (optional), e.g. scene, mood, selling points
            productName: Product name (optional)
            productDescription: Selling-point description (optional)
            personaImages: Person reference images (optional, ≤10) to set the on-screen person
            personaGender: Model gender: male / female / any
            personaAge: Age group: teenager / youth / middle_aged / senior
            personaEthnicity: Appearance: caucasian / asian / latino / african / middle_eastern
            personaBodyType: Body type: slim / standard / athletic / chubby
            language: Voice-over language (script clone only): zh / en / ja / ko / es / pt / de / fr / it / pl / instrumental (no voice-over)
            market: Target market (script clone only), affects localization: north_america / europe / china / japan / korea / sea / brazil
        """
        return self._run(
            clean({"model": model, "cloneMode": cloneMode, "videoUrls": videoUrls, "imageUrls": imageUrls, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "prompt": prompt, "productName": productName, "productDescription": productDescription, "personaImages": personaImages, "personaGender": personaGender, "personaAge": personaAge, "personaEthnicity": personaEthnicity, "personaBodyType": personaBodyType, "language": language, "market": market}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class VproImageToVideo(TaskCapability):
    """VPro Video — Image / First-Last Frame Video.

    ``POST /api/octoway/generator/vpro``
    """

    D = Descriptor(id="vpro/image-to-video", mode="async", method="POST", path="/api/octoway/generator/vpro", query_path="/api/octoway/info/vpro?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: Optional[str] = None, firstFrameUrl: str, lastFrameUrl: Optional[str] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: minimax-h3-v / seedance-2.0 / seedance-2.0-fast / seedance-2.5 (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            firstFrameUrl: First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls
            lastFrameUrl: Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return self._submit(clean({"model": model, "prompt": prompt, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options)

    def run(self, *, model: str, prompt: Optional[str] = None, firstFrameUrl: str, lastFrameUrl: Optional[str] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: minimax-h3-v / seedance-2.0 / seedance-2.0-fast / seedance-2.5 (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            firstFrameUrl: First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls
            lastFrameUrl: Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class VproReferenceToVideo(TaskCapability):
    """VPro Video — Reference to Video.

    ``POST /api/octoway/generator/vpro``
    """

    D = Descriptor(id="vpro/reference-to-video", mode="async", method="POST", path="/api/octoway/generator/vpro", query_path="/api/octoway/info/vpro?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[Any]] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: minimax-h3-v / seedance-2.0 / seedance-2.0-fast / seedance-2.5 (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            imageUrls: Reference image URL array (≤7, publicly reachable); send at least one of imageUrls / videoUrls
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio: 21:9 / 16:9 / 4:3 / 1:1 / 3:4 / 9:16
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return self._submit(clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options)

    def run(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[Any]] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: minimax-h3-v / seedance-2.0 / seedance-2.0-fast / seedance-2.5 (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            imageUrls: Reference image URL array (≤7, publicly reachable); send at least one of imageUrls / videoUrls
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio: 21:9 / 16:9 / 4:3 / 1:1 / 3:4 / 9:16
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class VproTextToVideo(TaskCapability):
    """VPro Video — Text to Video.

    ``POST /api/octoway/generator/vpro``
    """

    D = Descriptor(id="vpro/text-to-video", mode="async", method="POST", path="/api/octoway/generator/vpro", query_path="/api/octoway/info/vpro?id={id}", content_type="application/json")

    def submit(self, *, model: str, prompt: str, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Task:
        """Submit only and return a :class:`Task` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: minimax-h3-v / seedance-2.0 / seedance-2.0-fast / seedance-2.5 (see the sub-model table below)
            prompt: Video description (required for text-to-video)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio: 21:9 / 16:9 / 4:3 / 1:1 / 3:4 / 9:16
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return self._submit(clean({"model": model, "prompt": prompt, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options)

    def run(self, *, model: str, prompt: str, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: minimax-h3-v / seedance-2.0 / seedance-2.0-fast / seedance-2.5 (see the sub-model table below)
            prompt: Video description (required for text-to-video)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio: 21:9 / 16:9 / 4:3 / 1:1 / 3:4 / 9:16
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return self._run(
            clean({"model": model, "prompt": prompt, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class NsMusicElevenlabs:
    def __init__(self, http: SyncHttp) -> None:
        self.sound_effect = ElevenlabsSoundEffect(http)


class NsMusicLyria:
    def __init__(self, http: SyncHttp) -> None:
        self.music = LyriaMusic(http)


class NsMusicMinimaxMusic:
    def __init__(self, http: SyncHttp) -> None:
        self.music = MinimaxMusicMusic(http)


class NsMusicMureka:
    def __init__(self, http: SyncHttp) -> None:
        self.music = MurekaMusic(http)


class NsMusicSuno:
    def __init__(self, http: SyncHttp) -> None:
        self.add_instrumental = SunoAddInstrumental(http)
        self.add_vocals = SunoAddVocals(http)
        self.adjust_speed = SunoAdjustSpeed(http)
        self.audio_crop = SunoAudioCrop(http)
        self.audio_fade = SunoAudioFade(http)
        self.cover = SunoCover(http)
        self.create = SunoCreate(http)
        self.custom_model = SunoCustomModel(http)
        self.download = SunoDownload(http)
        self.export = SunoExport(http)
        self.extend = SunoExtend(http)
        self.gen_stem_all = SunoGenStemAll(http)
        self.gen_stem_two = SunoGenStemTwo(http)
        self.image_generate = SunoImageGenerate(http)
        self.inspiration = SunoInspiration(http)
        self.lyrics = SunoLyrics(http)
        self.mashup = SunoMashup(http)
        self.mashup_lyrics = SunoMashupLyrics(http)
        self.midi = SunoMidi(http)
        self.persona = SunoPersona(http)
        self.playlist_create = SunoPlaylistCreate(http)
        self.remaster = SunoRemaster(http)
        self.replace_auto = SunoReplaceAuto(http)
        self.replace_merge = SunoReplaceMerge(http)
        self.replace_section = SunoReplaceSection(http)
        self.sample = SunoSample(http)
        self.sound = SunoSound(http)
        self.upload = SunoUpload(http)
        self.upload_cover = SunoUploadCover(http)
        self.upload_extend = SunoUploadExtend(http)
        self.upsample_tags = SunoUpsampleTags(http)
        self.use_styles_lyrics = SunoUseStylesLyrics(http)
        self.video_standalone = SunoVideoStandalone(http)
        self.voice_persona_complete = SunoVoicePersonaComplete(http)
        self.voice_persona_init = SunoVoicePersonaInit(http)


class NsMusic:
    def __init__(self, http: SyncHttp) -> None:
        self.elevenlabs = NsMusicElevenlabs(http)
        self.lyria = NsMusicLyria(http)
        self.minimax_music = NsMusicMinimaxMusic(http)
        self.mureka = NsMusicMureka(http)
        self.suno = NsMusicSuno(http)


class NsFfmpeg:
    def __init__(self, http: SyncHttp) -> None:
        self.burn_subtitle = FfmpegBurnSubtitle(http)
        self.compress = FfmpegCompress(http)
        self.concat = FfmpegConcat(http)
        self.concat_transition = FfmpegConcatTransition(http)
        self.extract_audio = FfmpegExtractAudio(http)
        self.extract_frame = FfmpegExtractFrame(http)
        self.frames = FfmpegFrames(http)
        self.mux = FfmpegMux(http)
        self.mux_timeline = FfmpegMuxTimeline(http)
        self.overlay_text = FfmpegOverlayText(http)
        self.probe = FfmpegProbe(http)
        self.qc = FfmpegQc(http)
        self.scale = FfmpegScale(http)
        self.thumbnail = FfmpegThumbnail(http)
        self.to_gif = FfmpegToGif(http)
        self.transcode = FfmpegTranscode(http)
        self.trim = FfmpegTrim(http)
        self.upload = FfmpegUpload(http)
        self.watermark = FfmpegWatermark(http)


class NsVideoGrok:
    def __init__(self, http: SyncHttp) -> None:
        self.grok_imagine_video = GrokGrokImagineVideo(http)
        self.grok_imagine_video_1_5_preview = GrokGrokImagineVideo15Preview(http)
        self.grok_video_1_5_max = GrokGrokVideo15Max(http)
        self.grok_video_1_5_pro = GrokGrokVideo15Pro(http)
        self.grok_video_3_max = GrokGrokVideo3Max(http)
        self.grok_video_3_pro = GrokGrokVideo3Pro(http)


class NsVideoHappywan:
    def __init__(self, http: SyncHttp) -> None:
        self.image_to_video = HappywanImageToVideo(http)
        self.reference_to_video = HappywanReferenceToVideo(http)
        self.text_to_video = HappywanTextToVideo(http)


class NsVideoHunyuan:
    def __init__(self, http: SyncHttp) -> None:
        self.image_to_video = HunyuanImageToVideo(http)
        self.text_to_video = HunyuanTextToVideo(http)


class NsVideoKling:
    def __init__(self, http: SyncHttp) -> None:
        self.image_to_video = KlingImageToVideo(http)
        self.reference_to_video = KlingReferenceToVideo(http)
        self.text_to_video = KlingTextToVideo(http)


class NsVideoMingmou:
    def __init__(self, http: SyncHttp) -> None:
        self.image_to_video = MingmouImageToVideo(http)
        self.text_to_video = MingmouTextToVideo(http)


class NsVideoMinimax:
    def __init__(self, http: SyncHttp) -> None:
        self.cf = MinimaxCf(http)
        self.fl2v = MinimaxFl2v(http)
        self.lh_multi_reference = MinimaxLhMultiReference(http)
        self.multi_reference = MinimaxMultiReference(http)
        self.text_to_video = MinimaxTextToVideo(http)


class NsVideoPixverse:
    def __init__(self, http: SyncHttp) -> None:
        self.image_to_video = PixverseImageToVideo(http)
        self.text_to_video = PixverseTextToVideo(http)


class NsVideoQwenVideo:
    def __init__(self, http: SyncHttp) -> None:
        self.image_to_video = QwenVideoImageToVideo(http)
        self.reference_to_video = QwenVideoReferenceToVideo(http)
        self.text_to_video = QwenVideoTextToVideo(http)
        self.video_edit = QwenVideoVideoEdit(http)


class NsVideoSeedance2:
    def __init__(self, http: SyncHttp) -> None:
        self.frames = Seedance2Frames(http)
        self.image_to_video = Seedance2ImageToVideo(http)
        self.seedance_1_0 = Seedance2Seedance10(http)
        self.text_to_video = Seedance2TextToVideo(http)


class NsVideoSora2:
    def __init__(self, http: SyncHttp) -> None:
        self.image_to_video = Sora2ImageToVideo(http)
        self.text_to_video = Sora2TextToVideo(http)


class NsVideoVeo:
    def __init__(self, http: SyncHttp) -> None:
        self.fast = VeoFast(http)
        self.frames = VeoFrames(http)
        self.image_to_video = VeoImageToVideo(http)
        self.text_to_video = VeoTextToVideo(http)


class NsVideoVidu:
    def __init__(self, http: SyncHttp) -> None:
        self.image_to_video = ViduImageToVideo(http)
        self.reference_to_video = ViduReferenceToVideo(http)
        self.text_to_video = ViduTextToVideo(http)


class NsVideoViralClone:
    def __init__(self, http: SyncHttp) -> None:
        self.motion = ViralCloneMotion(http)
        self.script = ViralCloneScript(http)


class NsVideoVpro:
    def __init__(self, http: SyncHttp) -> None:
        self.image_to_video = VproImageToVideo(http)
        self.reference_to_video = VproReferenceToVideo(http)
        self.text_to_video = VproTextToVideo(http)


class NsVideo:
    def __init__(self, http: SyncHttp) -> None:
        self.grok = NsVideoGrok(http)
        self.happywan = NsVideoHappywan(http)
        self.hunyuan = NsVideoHunyuan(http)
        self.kling = NsVideoKling(http)
        self.mingmou = NsVideoMingmou(http)
        self.minimax = NsVideoMinimax(http)
        self.pixverse = NsVideoPixverse(http)
        self.qwen_video = NsVideoQwenVideo(http)
        self.seedance2 = NsVideoSeedance2(http)
        self.sora2 = NsVideoSora2(http)
        self.veo = NsVideoVeo(http)
        self.vidu = NsVideoVidu(http)
        self.viral_clone = NsVideoViralClone(http)
        self.vpro = NsVideoVpro(http)


class NsImageHunyuanImage:
    def __init__(self, http: SyncHttp) -> None:
        self._3d = HunyuanImage3d(http)
        self.image_to_image = HunyuanImageImageToImage(http)
        self.panorama = HunyuanImagePanorama(http)
        self.text_to_image = HunyuanImageTextToImage(http)


class NsImageKlingImage:
    def __init__(self, http: SyncHttp) -> None:
        self.image_to_image = KlingImageImageToImage(http)
        self.text_to_image = KlingImageTextToImage(http)


class NsImageMingmouImage:
    def __init__(self, http: SyncHttp) -> None:
        self.text_to_image = MingmouImageTextToImage(http)


class NsImageMj:
    def __init__(self, http: SyncHttp) -> None:
        self.text_to_image = MjTextToImage(http)


class NsImageNano:
    def __init__(self, http: SyncHttp) -> None:
        self.image_to_image = NanoImageToImage(http)
        self.sync_call = NanoSyncCall(http)
        self.sync_call_multipart = NanoSyncCallMultipart(http)
        self.text_to_image = NanoTextToImage(http)


class NsImageQwen:
    def __init__(self, http: SyncHttp) -> None:
        self.image_edit = QwenImageEdit(http)
        self.text_to_image = QwenTextToImage(http)


class NsImageSeedream:
    def __init__(self, http: SyncHttp) -> None:
        self.image_to_image = SeedreamImageToImage(http)
        self.text_to_image = SeedreamTextToImage(http)


class NsImageGptImage:
    def __init__(self, http: SyncHttp) -> None:
        self.image_to_image = SoraImageToImage(http)
        self.sync_call = SoraSyncCall(http)
        self.sync_call_edits = SoraSyncCallEdits(http)
        self.sync_call_variations = SoraSyncCallVariations(http)
        self.text_to_image = SoraTextToImage(http)


class NsImageViduImage:
    def __init__(self, http: SyncHttp) -> None:
        self.image_to_image = ViduImageImageToImage(http)
        self.text_to_image = ViduImageTextToImage(http)


class NsImage:
    def __init__(self, http: SyncHttp) -> None:
        self.hunyuan_image = NsImageHunyuanImage(http)
        self.kling_image = NsImageKlingImage(http)
        self.mingmou_image = NsImageMingmouImage(http)
        self.mj = NsImageMj(http)
        self.nano = NsImageNano(http)
        self.qwen = NsImageQwen(http)
        self.seedream = NsImageSeedream(http)
        self.gpt_image = NsImageGptImage(http)
        self.vidu_image = NsImageViduImage(http)


class NsAsrQwenAsr:
    def __init__(self, http: SyncHttp) -> None:
        self.fast_recognition = QwenAsrFastRecognition(http)
        self.file_transcription = QwenAsrFileTranscription(http)


class NsAsr:
    def __init__(self, http: SyncHttp) -> None:
        self.qwen_asr = NsAsrQwenAsr(http)


class NsTts:
    def __init__(self, http: SyncHttp) -> None:
        self.synthesize = TtsSynthesize(http)


class CapabilityNamespaces:
    """``client.image`` / ``video`` / ``music`` / ``asr`` / ``ffmpeg`` / ``tts``, generated from the spec."""

    music: NsMusic
    ffmpeg: NsFfmpeg
    video: NsVideo
    image: NsImage
    asr: NsAsr
    tts: NsTts

    def _init_namespaces(self, http: SyncHttp) -> None:
        self.music = NsMusic(http)
        self.ffmpeg = NsFfmpeg(http)
        self.video = NsVideo(http)
        self.image = NsImage(http)
        self.asr = NsAsr(http)
        self.tts = NsTts(http)


class AsyncElevenlabsSoundEffect(AsyncTaskCapability):
    """ElevenLabs SFX — Generate Sound Effect.

    ``POST /api/octoway/generator/elevenlabs``
    """

    D = Descriptor(id="elevenlabs/sound-effect", mode="async", method="POST", path="/api/octoway/generator/elevenlabs", query_path="/api/octoway/info/elevenlabs?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: str, duration: Optional[int] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: elevenlabs-sound-v2
            prompt: Sound effect description
            duration: Duration (sec) 1-30, default 5
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "duration": duration}, extra), request_options)

    async def run(self, *, model: str, prompt: str, duration: Optional[int] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: elevenlabs-sound-v2
            prompt: Sound effect description
            duration: Duration (sec) 1-30, default 5
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "duration": duration}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncFfmpegBurnSubtitle(AsyncTaskCapability):
    """FFmpeg — Burn Subtitle.

    ``POST /v1/ffmpeg/burn_subtitle``
    """

    D = Descriptor(id="ffmpeg/burn_subtitle", mode="async", method="POST", path="/v1/ffmpeg/burn_subtitle", query_path="/v1/ffmpeg/info?id={id}", content_type="application/json")

    async def submit(self, *, inputUrl: str, subtitleUrl: str, mode: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            subtitleUrl: Subtitle file URL (trusted allowlist domain); recognizes .srt / .ass / .vtt, other extensions treated as .srt
            mode: Mode: soft (mov_text switchable track, no re-encode, mp4 output) / hard (burned into pixels, video re-encoded, audio copied), default soft
            webhookUrl: Completion webhook URL (optional)
        """
        return await self._submit(clean({"inputUrl": inputUrl, "subtitleUrl": subtitleUrl, "mode": mode, "webhookUrl": webhookUrl}, extra), request_options)

    async def run(self, *, inputUrl: str, subtitleUrl: str, mode: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            subtitleUrl: Subtitle file URL (trusted allowlist domain); recognizes .srt / .ass / .vtt, other extensions treated as .srt
            mode: Mode: soft (mov_text switchable track, no re-encode, mp4 output) / hard (burned into pixels, video re-encoded, audio copied), default soft
            webhookUrl: Completion webhook URL (optional)
        """
        return await self._run(
            clean({"inputUrl": inputUrl, "subtitleUrl": subtitleUrl, "mode": mode, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncFfmpegCompress(AsyncTaskCapability):
    """FFmpeg — Compress.

    ``POST /v1/ffmpeg/compress``
    """

    D = Descriptor(id="ffmpeg/compress", mode="async", method="POST", path="/v1/ffmpeg/compress", query_path="/v1/ffmpeg/info?id={id}", content_type="application/json")

    async def submit(self, *, inputUrl: str, crf: Optional[int] = None, targetBitrate: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            crf: Quality [18,32], higher = smaller, default 26
            targetBitrate: Target bitrate [100k,8000k]; alternative to crf
            webhookUrl: Completion webhook URL (optional)
        """
        return await self._submit(clean({"inputUrl": inputUrl, "crf": crf, "targetBitrate": targetBitrate, "webhookUrl": webhookUrl}, extra), request_options)

    async def run(self, *, inputUrl: str, crf: Optional[int] = None, targetBitrate: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            crf: Quality [18,32], higher = smaller, default 26
            targetBitrate: Target bitrate [100k,8000k]; alternative to crf
            webhookUrl: Completion webhook URL (optional)
        """
        return await self._run(
            clean({"inputUrl": inputUrl, "crf": crf, "targetBitrate": targetBitrate, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncFfmpegConcat(AsyncTaskCapability):
    """FFmpeg — Concat.

    ``POST /v1/ffmpeg/concat``
    """

    D = Descriptor(id="ffmpeg/concat", mode="async", method="POST", path="/v1/ffmpeg/concat", query_path="/v1/ffmpeg/info?id={id}", content_type="application/json")

    async def submit(self, *, inputUrls: List[str], webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            inputUrls: Video URL array, 2-200; order is the concat order; mismatched codec/resolution is auto re-encoded to align
            webhookUrl: Completion webhook URL (optional)
        """
        return await self._submit(clean({"inputUrls": inputUrls, "webhookUrl": webhookUrl}, extra), request_options)

    async def run(self, *, inputUrls: List[str], webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            inputUrls: Video URL array, 2-200; order is the concat order; mismatched codec/resolution is auto re-encoded to align
            webhookUrl: Completion webhook URL (optional)
        """
        return await self._run(
            clean({"inputUrls": inputUrls, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncFfmpegConcatTransition(AsyncTaskCapability):
    """FFmpeg — Concat with Transitions.

    ``POST /v1/ffmpeg/concat_transition``
    """

    D = Descriptor(id="ffmpeg/concat_transition", mode="async", method="POST", path="/v1/ffmpeg/concat_transition", query_path="/v1/ffmpeg/info?id={id}", content_type="application/json")

    async def submit(self, *, inputUrls: List[str], transitions: List[Dict[str, Any]], headFadeInMs: Optional[int] = None, tailFadeOutMs: Optional[int] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            inputUrls: Video URL array, 2-500, in play order
            transitions: Per-seam transitions, length exactly inputUrls − 1; each { index: 0..N-2 ascending, kind: none / crossfade / dip, durationMs: ms (0 for none) }. crossfade shortens total length via overlap; dip is dip-to-black and keeps total length
            headFadeInMs: Head fade-in from black (ms), default 0; does not change total length
            tailFadeOutMs: Tail fade-out to black (ms), default 0; does not change total length
            webhookUrl: Completion webhook URL (optional)
        """
        return await self._submit(clean({"inputUrls": inputUrls, "transitions": transitions, "headFadeInMs": headFadeInMs, "tailFadeOutMs": tailFadeOutMs, "webhookUrl": webhookUrl}, extra), request_options)

    async def run(self, *, inputUrls: List[str], transitions: List[Dict[str, Any]], headFadeInMs: Optional[int] = None, tailFadeOutMs: Optional[int] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            inputUrls: Video URL array, 2-500, in play order
            transitions: Per-seam transitions, length exactly inputUrls − 1; each { index: 0..N-2 ascending, kind: none / crossfade / dip, durationMs: ms (0 for none) }. crossfade shortens total length via overlap; dip is dip-to-black and keeps total length
            headFadeInMs: Head fade-in from black (ms), default 0; does not change total length
            tailFadeOutMs: Tail fade-out to black (ms), default 0; does not change total length
            webhookUrl: Completion webhook URL (optional)
        """
        return await self._run(
            clean({"inputUrls": inputUrls, "transitions": transitions, "headFadeInMs": headFadeInMs, "tailFadeOutMs": tailFadeOutMs, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncFfmpegExtractAudio(AsyncTaskCapability):
    """FFmpeg — Extract Audio.

    ``POST /v1/ffmpeg/extract_audio``
    """

    D = Descriptor(id="ffmpeg/extract_audio", mode="async", method="POST", path="/v1/ffmpeg/extract_audio", query_path="/v1/ffmpeg/info?id={id}", content_type="application/json")

    async def submit(self, *, inputUrl: str, format: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            format: Audio format: mp3 / aac / wav, default mp3
            webhookUrl: Completion webhook URL (optional)
        """
        return await self._submit(clean({"inputUrl": inputUrl, "format": format, "webhookUrl": webhookUrl}, extra), request_options)

    async def run(self, *, inputUrl: str, format: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            format: Audio format: mp3 / aac / wav, default mp3
            webhookUrl: Completion webhook URL (optional)
        """
        return await self._run(
            clean({"inputUrl": inputUrl, "format": format, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncFfmpegExtractFrame(AsyncTaskCapability):
    """FFmpeg — Extract Single Frame.

    ``POST /v1/ffmpeg/extract_frame``
    """

    D = Descriptor(id="ffmpeg/extract_frame", mode="async", method="POST", path="/v1/ffmpeg/extract_frame", query_path="/v1/ffmpeg/info?id={id}", content_type="application/json")

    async def submit(self, *, inputUrl: str, position: Optional[Union[str, float]] = None, format: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            position: "last" for the last frame (default), or a number of seconds for that moment; a value past the duration falls back to the last frame
            format: Image format: png (default) / jpg
            webhookUrl: Completion webhook URL (optional)
        """
        return await self._submit(clean({"inputUrl": inputUrl, "position": position, "format": format, "webhookUrl": webhookUrl}, extra), request_options)

    async def run(self, *, inputUrl: str, position: Optional[Union[str, float]] = None, format: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            position: "last" for the last frame (default), or a number of seconds for that moment; a value past the duration falls back to the last frame
            format: Image format: png (default) / jpg
            webhookUrl: Completion webhook URL (optional)
        """
        return await self._run(
            clean({"inputUrl": inputUrl, "position": position, "format": format, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncFfmpegFrames(AsyncTaskCapability):
    """FFmpeg — Extract Frames.

    ``POST /v1/ffmpeg/frames``
    """

    D = Descriptor(id="ffmpeg/frames", mode="async", method="POST", path="/v1/ffmpeg/frames", query_path="/v1/ffmpeg/info?id={id}", content_type="application/json")

    async def submit(self, *, inputUrl: str, interval: Optional[float] = None, fps: Optional[float] = None, format: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            interval: Interval (sec) [0.5,60], default 1; or use fps
            fps: Frames per sec [0.1,5]; or use interval
            format: Image format: jpg / png, default jpg
            webhookUrl: Completion webhook URL (optional)
        """
        return await self._submit(clean({"inputUrl": inputUrl, "interval": interval, "fps": fps, "format": format, "webhookUrl": webhookUrl}, extra), request_options)

    async def run(self, *, inputUrl: str, interval: Optional[float] = None, fps: Optional[float] = None, format: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            interval: Interval (sec) [0.5,60], default 1; or use fps
            fps: Frames per sec [0.1,5]; or use interval
            format: Image format: jpg / png, default jpg
            webhookUrl: Completion webhook URL (optional)
        """
        return await self._run(
            clean({"inputUrl": inputUrl, "interval": interval, "fps": fps, "format": format, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncFfmpegMux(AsyncTaskCapability):
    """FFmpeg — Mux Audio.

    ``POST /v1/ffmpeg/mux``
    """

    D = Descriptor(id="ffmpeg/mux", mode="async", method="POST", path="/v1/ffmpeg/mux", query_path="/v1/ffmpeg/info?id={id}", content_type="application/json")

    async def submit(self, *, inputUrl: str, audioUrl: str, mode: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            audioUrl: Audio URL (allowlist domain)
            mode: replace / add audio track, default replace
            webhookUrl: Completion webhook URL (optional)
        """
        return await self._submit(clean({"inputUrl": inputUrl, "audioUrl": audioUrl, "mode": mode, "webhookUrl": webhookUrl}, extra), request_options)

    async def run(self, *, inputUrl: str, audioUrl: str, mode: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            audioUrl: Audio URL (allowlist domain)
            mode: replace / add audio track, default replace
            webhookUrl: Completion webhook URL (optional)
        """
        return await self._run(
            clean({"inputUrl": inputUrl, "audioUrl": audioUrl, "mode": mode, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncFfmpegMuxTimeline(AsyncTaskCapability):
    """FFmpeg — Timeline Audio Mux.

    ``POST /v1/ffmpeg/mux_timeline``
    """

    D = Descriptor(id="ffmpeg/mux_timeline", mode="async", method="POST", path="/v1/ffmpeg/mux_timeline", query_path="/v1/ffmpeg/info?id={id}", content_type="application/json")

    async def submit(self, *, inputUrl: str, audioUrls: List[str], offsets: List[float], mode: Optional[str] = None, keepVideoLength: Optional[bool] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            audioUrls: Audio URL array, 1-100, all on allowlist domains
            offsets: Start offset (sec) per audio; length must equal audioUrls, non-negative and non-decreasing
            mode: replace drops the original track (default) / add mixes with it (auto-falls back to replace when the video has no audio track)
            keepVideoLength: Whether output equals the video length: true (default) pads silence if short, trims if long; false leaves it unconstrained
            webhookUrl: Completion webhook URL (optional)
        """
        return await self._submit(clean({"inputUrl": inputUrl, "audioUrls": audioUrls, "offsets": offsets, "mode": mode, "keepVideoLength": keepVideoLength, "webhookUrl": webhookUrl}, extra), request_options)

    async def run(self, *, inputUrl: str, audioUrls: List[str], offsets: List[float], mode: Optional[str] = None, keepVideoLength: Optional[bool] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            audioUrls: Audio URL array, 1-100, all on allowlist domains
            offsets: Start offset (sec) per audio; length must equal audioUrls, non-negative and non-decreasing
            mode: replace drops the original track (default) / add mixes with it (auto-falls back to replace when the video has no audio track)
            keepVideoLength: Whether output equals the video length: true (default) pads silence if short, trims if long; false leaves it unconstrained
            webhookUrl: Completion webhook URL (optional)
        """
        return await self._run(
            clean({"inputUrl": inputUrl, "audioUrls": audioUrls, "offsets": offsets, "mode": mode, "keepVideoLength": keepVideoLength, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncFfmpegOverlayText(AsyncTaskCapability):
    """FFmpeg — Character Nameplate.

    ``POST /v1/ffmpeg/overlay_text``
    """

    D = Descriptor(id="ffmpeg/overlay_text", mode="async", method="POST", path="/v1/ffmpeg/overlay_text", query_path="/v1/ffmpeg/info?id={id}", content_type="application/json")

    async def submit(self, *, inputUrl: str, overlays: List[Dict[str, Any]], webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            overlays: Nameplate array, 1-4 items; each { style: style name (currently only nameplate), startMs: appearance time in ms (>=0), durationMs: display length in ms (>0), slot: vertical slot 0-3 (default 0, no duplicates within one request), title: character name (required, single line <=64 chars), subtitle: role subtitle (optional, single line <=64 chars), align: horizontal alignment (optional, left / right / center, default left; title and subtitle align together, right uses the same margin as left) }. A window past the video end is clamped to the tail; an item starting after the end is silently dropped
            webhookUrl: Completion webhook URL (optional)
        """
        return await self._submit(clean({"inputUrl": inputUrl, "overlays": overlays, "webhookUrl": webhookUrl}, extra), request_options)

    async def run(self, *, inputUrl: str, overlays: List[Dict[str, Any]], webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            overlays: Nameplate array, 1-4 items; each { style: style name (currently only nameplate), startMs: appearance time in ms (>=0), durationMs: display length in ms (>0), slot: vertical slot 0-3 (default 0, no duplicates within one request), title: character name (required, single line <=64 chars), subtitle: role subtitle (optional, single line <=64 chars), align: horizontal alignment (optional, left / right / center, default left; title and subtitle align together, right uses the same margin as left) }. A window past the video end is clamped to the tail; an item starting after the end is silently dropped
            webhookUrl: Completion webhook URL (optional)
        """
        return await self._run(
            clean({"inputUrl": inputUrl, "overlays": overlays, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncFfmpegProbe(AsyncTaskCapability):
    """FFmpeg — Media Probe.

    ``POST /v1/ffmpeg/probe``
    """

    D = Descriptor(id="ffmpeg/probe", mode="async", method="POST", path="/v1/ffmpeg/probe", query_path="/v1/ffmpeg/info?id={id}", content_type="application/json")

    async def submit(self, *, inputUrl: str, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
        """
        return await self._submit(clean({"inputUrl": inputUrl}, extra), request_options)

    async def run(self, *, inputUrl: str, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
        """
        return await self._run(
            clean({"inputUrl": inputUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncFfmpegQc(AsyncTaskCapability):
    """FFmpeg — Deep QC.

    ``POST /v1/ffmpeg/qc``
    """

    D = Descriptor(id="ffmpeg/qc", mode="async", method="POST", path="/v1/ffmpeg/qc", query_path="/v1/ffmpeg/info?id={id}", content_type="application/json")

    async def submit(self, *, inputUrl: str, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            webhookUrl: Completion webhook URL (optional)
        """
        return await self._submit(clean({"inputUrl": inputUrl, "webhookUrl": webhookUrl}, extra), request_options)

    async def run(self, *, inputUrl: str, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            webhookUrl: Completion webhook URL (optional)
        """
        return await self._run(
            clean({"inputUrl": inputUrl, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncFfmpegScale(AsyncTaskCapability):
    """FFmpeg — Scale.

    ``POST /v1/ffmpeg/scale``
    """

    D = Descriptor(id="ffmpeg/scale", mode="async", method="POST", path="/v1/ffmpeg/scale", query_path="/v1/ffmpeg/info?id={id}", content_type="application/json")

    async def submit(self, *, inputUrl: str, resolution: str, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            resolution: Target: 480p / 720p / 1080p
            webhookUrl: Completion webhook URL (optional)
        """
        return await self._submit(clean({"inputUrl": inputUrl, "resolution": resolution, "webhookUrl": webhookUrl}, extra), request_options)

    async def run(self, *, inputUrl: str, resolution: str, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            resolution: Target: 480p / 720p / 1080p
            webhookUrl: Completion webhook URL (optional)
        """
        return await self._run(
            clean({"inputUrl": inputUrl, "resolution": resolution, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncFfmpegThumbnail(AsyncTaskCapability):
    """FFmpeg — Thumbnail.

    ``POST /v1/ffmpeg/thumbnail``
    """

    D = Descriptor(id="ffmpeg/thumbnail", mode="async", method="POST", path="/v1/ffmpeg/thumbnail", query_path="/v1/ffmpeg/info?id={id}", content_type="application/json")

    async def submit(self, *, inputUrl: str, time: Optional[float] = None, format: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            time: Capture time (sec, >=0), default 0
            format: Image format: jpg / png, default jpg
            webhookUrl: Completion webhook URL (optional)
        """
        return await self._submit(clean({"inputUrl": inputUrl, "time": time, "format": format, "webhookUrl": webhookUrl}, extra), request_options)

    async def run(self, *, inputUrl: str, time: Optional[float] = None, format: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            time: Capture time (sec, >=0), default 0
            format: Image format: jpg / png, default jpg
            webhookUrl: Completion webhook URL (optional)
        """
        return await self._run(
            clean({"inputUrl": inputUrl, "time": time, "format": format, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncFfmpegToGif(AsyncTaskCapability):
    """FFmpeg — Video to GIF.

    ``POST /v1/ffmpeg/to_gif``
    """

    D = Descriptor(id="ffmpeg/to_gif", mode="async", method="POST", path="/v1/ffmpeg/to_gif", query_path="/v1/ffmpeg/info?id={id}", content_type="application/json")

    async def submit(self, *, inputUrl: str, fps: Optional[int] = None, width: Optional[int] = None, start: Optional[float] = None, duration: Optional[float] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            fps: FPS [5,25], default 12
            width: Width px [160,720], aspect-kept, default 480
            start: Start sec, default 0
            duration: Clip length (sec), default full length
            webhookUrl: Completion webhook URL (optional)
        """
        return await self._submit(clean({"inputUrl": inputUrl, "fps": fps, "width": width, "start": start, "duration": duration, "webhookUrl": webhookUrl}, extra), request_options)

    async def run(self, *, inputUrl: str, fps: Optional[int] = None, width: Optional[int] = None, start: Optional[float] = None, duration: Optional[float] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            fps: FPS [5,25], default 12
            width: Width px [160,720], aspect-kept, default 480
            start: Start sec, default 0
            duration: Clip length (sec), default full length
            webhookUrl: Completion webhook URL (optional)
        """
        return await self._run(
            clean({"inputUrl": inputUrl, "fps": fps, "width": width, "start": start, "duration": duration, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncFfmpegTranscode(AsyncTaskCapability):
    """FFmpeg — Transcode.

    ``POST /v1/ffmpeg/transcode``
    """

    D = Descriptor(id="ffmpeg/transcode", mode="async", method="POST", path="/v1/ffmpeg/transcode", query_path="/v1/ffmpeg/info?id={id}", content_type="application/json")

    async def submit(self, *, inputUrl: str, format: Optional[str] = None, vcodec: Optional[str] = None, acodec: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            format: Container: mp4 / webm / mkv, default mp4
            vcodec: Video codec: h264 / h265 / vp9, default h264
            acodec: Audio codec: aac / opus / copy, default aac
            webhookUrl: Completion webhook URL (optional)
        """
        return await self._submit(clean({"inputUrl": inputUrl, "format": format, "vcodec": vcodec, "acodec": acodec, "webhookUrl": webhookUrl}, extra), request_options)

    async def run(self, *, inputUrl: str, format: Optional[str] = None, vcodec: Optional[str] = None, acodec: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            format: Container: mp4 / webm / mkv, default mp4
            vcodec: Video codec: h264 / h265 / vp9, default h264
            acodec: Audio codec: aac / opus / copy, default aac
            webhookUrl: Completion webhook URL (optional)
        """
        return await self._run(
            clean({"inputUrl": inputUrl, "format": format, "vcodec": vcodec, "acodec": acodec, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncFfmpegTrim(AsyncTaskCapability):
    """FFmpeg — Trim.

    ``POST /v1/ffmpeg/trim``
    """

    D = Descriptor(id="ffmpeg/trim", mode="async", method="POST", path="/v1/ffmpeg/trim", query_path="/v1/ffmpeg/info?id={id}", content_type="application/json")

    async def submit(self, *, inputUrl: str, start: float, end: float, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            start: Start time (sec, >=0)
            end: End time (sec, >start)
            webhookUrl: Completion webhook URL (optional)
        """
        return await self._submit(clean({"inputUrl": inputUrl, "start": start, "end": end, "webhookUrl": webhookUrl}, extra), request_options)

    async def run(self, *, inputUrl: str, start: float, end: float, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            start: Start time (sec, >=0)
            end: End time (sec, >start)
            webhookUrl: Completion webhook URL (optional)
        """
        return await self._run(
            clean({"inputUrl": inputUrl, "start": start, "end": end, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncFfmpegUpload(AsyncTaskCapability):
    """FFmpeg — Upload File.

    ``POST /v1/ffmpeg/upload``
    """

    D = Descriptor(id="ffmpeg/upload", mode="async", method="POST", path="/v1/ffmpeg/upload", query_path="/v1/ffmpeg/info?id={id}", content_type="multipart/form-data", file_fields=("file",))

    async def submit(self, *, file: Uploadable, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            file: Media file, <=200MB (multipart form field)
        """
        return await self._submit(clean({"file": file}, extra), request_options)

    async def run(self, *, file: Uploadable, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            file: Media file, <=200MB (multipart form field)
        """
        return await self._run(
            clean({"file": file}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncFfmpegWatermark(AsyncTaskCapability):
    """FFmpeg — Watermark.

    ``POST /v1/ffmpeg/watermark``
    """

    D = Descriptor(id="ffmpeg/watermark", mode="async", method="POST", path="/v1/ffmpeg/watermark", query_path="/v1/ffmpeg/info?id={id}", content_type="application/json")

    async def submit(self, *, inputUrl: str, imageUrl: str, position: Optional[str] = None, opacity: Optional[float] = None, margin: Optional[int] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            imageUrl: Watermark image URL (allowlist domain)
            position: Position: tl / tr / bl / br / center, default br
            opacity: Opacity [0,1], default 1.0
            margin: Margin px [0,200], default 10
            webhookUrl: Completion webhook URL (optional)
        """
        return await self._submit(clean({"inputUrl": inputUrl, "imageUrl": imageUrl, "position": position, "opacity": opacity, "margin": margin, "webhookUrl": webhookUrl}, extra), request_options)

    async def run(self, *, inputUrl: str, imageUrl: str, position: Optional[str] = None, opacity: Optional[float] = None, margin: Optional[int] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            inputUrl: Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN
            imageUrl: Watermark image URL (allowlist domain)
            position: Position: tl / tr / bl / br / center, default br
            opacity: Opacity [0,1], default 1.0
            margin: Margin px [0,200], default 10
            webhookUrl: Completion webhook URL (optional)
        """
        return await self._run(
            clean({"inputUrl": inputUrl, "imageUrl": imageUrl, "position": position, "opacity": opacity, "margin": margin, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncGrokGrokImagineVideo(AsyncTaskCapability):
    """Grok Video — grok-imagine-video.

    ``POST /api/octoway/generator/grok``
    """

    D = Descriptor(id="grok/grok-imagine-video", mode="async", method="POST", path="/api/octoway/generator/grok", query_path="/api/octoway/info/grok?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[str]] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, mode: Optional[str] = None, nsfwChecker: Optional[bool] = None, callBackUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Fixed: grok-imagine-video
            prompt: Video description
            imageUrls: Image-to-video reference image(s), multiple supported (optional).
            duration: Duration (sec), custom >=1, default 6; directly affects billing.
            resolution: 480p / 720p only (invalid falls back to 480p), default 480p.
            aspectRatio: Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9
            mode: fun / normal / spicy (invalid ignored)
            nsfwChecker: Enable NSFW check, default false
            callBackUrl: Completion callback URL
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "mode": mode, "nsfwChecker": nsfwChecker, "callBackUrl": callBackUrl}, extra), request_options)

    async def run(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[str]] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, mode: Optional[str] = None, nsfwChecker: Optional[bool] = None, callBackUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Fixed: grok-imagine-video
            prompt: Video description
            imageUrls: Image-to-video reference image(s), multiple supported (optional).
            duration: Duration (sec), custom >=1, default 6; directly affects billing.
            resolution: 480p / 720p only (invalid falls back to 480p), default 480p.
            aspectRatio: Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9
            mode: fun / normal / spicy (invalid ignored)
            nsfwChecker: Enable NSFW check, default false
            callBackUrl: Completion callback URL
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "mode": mode, "nsfwChecker": nsfwChecker, "callBackUrl": callBackUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncGrokGrokImagineVideo15Preview(AsyncTaskCapability):
    """Grok Video — grok-imagine-video-1.5-preview.

    ``POST /api/octoway/generator/grok``
    """

    D = Descriptor(id="grok/grok-imagine-video-1.5-preview", mode="async", method="POST", path="/api/octoway/generator/grok", query_path="/api/octoway/info/grok?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[str]] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, mode: Optional[str] = None, nsfwChecker: Optional[bool] = None, callBackUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Fixed: grok-imagine-video-1.5-preview
            prompt: Video description
            imageUrls: Image-to-video reference image, single only (optional).
            duration: Duration (sec), custom >=1, default 6; directly affects billing.
            resolution: 480p / 720p only (invalid falls back to 480p), default 480p.
            aspectRatio: Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9
            mode: fun / normal / spicy (invalid ignored)
            nsfwChecker: Enable NSFW check, default false
            callBackUrl: Completion callback URL
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "mode": mode, "nsfwChecker": nsfwChecker, "callBackUrl": callBackUrl}, extra), request_options)

    async def run(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[str]] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, mode: Optional[str] = None, nsfwChecker: Optional[bool] = None, callBackUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Fixed: grok-imagine-video-1.5-preview
            prompt: Video description
            imageUrls: Image-to-video reference image, single only (optional).
            duration: Duration (sec), custom >=1, default 6; directly affects billing.
            resolution: 480p / 720p only (invalid falls back to 480p), default 480p.
            aspectRatio: Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9
            mode: fun / normal / spicy (invalid ignored)
            nsfwChecker: Enable NSFW check, default false
            callBackUrl: Completion callback URL
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "mode": mode, "nsfwChecker": nsfwChecker, "callBackUrl": callBackUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncGrokGrokVideo15Max(AsyncTaskCapability):
    """Grok Video — grok-video-1.5-max.

    ``POST /api/octoway/generator/grok``
    """

    D = Descriptor(id="grok/grok-video-1.5-max", mode="async", method="POST", path="/api/octoway/generator/grok", query_path="/api/octoway/info/grok?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[str]] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, mode: Optional[str] = None, nsfwChecker: Optional[bool] = None, callBackUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Fixed: grok-video-1.5-max
            prompt: Video description
            imageUrls: First-frame reference image for image-to-video (optional).
            duration: Duration (sec), custom >=1, default 6; directly affects billing.
            resolution: 480p / 540p / 720p / 1080p, default 480p.
            aspectRatio: Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9
            mode: fun / normal / spicy (invalid ignored)
            nsfwChecker: Enable NSFW check, default false
            callBackUrl: Completion callback URL
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "mode": mode, "nsfwChecker": nsfwChecker, "callBackUrl": callBackUrl}, extra), request_options)

    async def run(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[str]] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, mode: Optional[str] = None, nsfwChecker: Optional[bool] = None, callBackUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Fixed: grok-video-1.5-max
            prompt: Video description
            imageUrls: First-frame reference image for image-to-video (optional).
            duration: Duration (sec), custom >=1, default 6; directly affects billing.
            resolution: 480p / 540p / 720p / 1080p, default 480p.
            aspectRatio: Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9
            mode: fun / normal / spicy (invalid ignored)
            nsfwChecker: Enable NSFW check, default false
            callBackUrl: Completion callback URL
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "mode": mode, "nsfwChecker": nsfwChecker, "callBackUrl": callBackUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncGrokGrokVideo15Pro(AsyncTaskCapability):
    """Grok Video — grok-video-1.5-pro.

    ``POST /api/octoway/generator/grok``
    """

    D = Descriptor(id="grok/grok-video-1.5-pro", mode="async", method="POST", path="/api/octoway/generator/grok", query_path="/api/octoway/info/grok?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[str]] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, mode: Optional[str] = None, nsfwChecker: Optional[bool] = None, callBackUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Fixed: grok-video-1.5-pro
            prompt: Video description
            imageUrls: First-frame reference image for image-to-video (optional).
            duration: Duration (sec), custom >=1, default 6; directly affects billing.
            resolution: 480p / 540p / 720p / 1080p, default 480p.
            aspectRatio: Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9
            mode: fun / normal / spicy (invalid ignored)
            nsfwChecker: Enable NSFW check, default false
            callBackUrl: Completion callback URL
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "mode": mode, "nsfwChecker": nsfwChecker, "callBackUrl": callBackUrl}, extra), request_options)

    async def run(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[str]] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, mode: Optional[str] = None, nsfwChecker: Optional[bool] = None, callBackUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Fixed: grok-video-1.5-pro
            prompt: Video description
            imageUrls: First-frame reference image for image-to-video (optional).
            duration: Duration (sec), custom >=1, default 6; directly affects billing.
            resolution: 480p / 540p / 720p / 1080p, default 480p.
            aspectRatio: Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9
            mode: fun / normal / spicy (invalid ignored)
            nsfwChecker: Enable NSFW check, default false
            callBackUrl: Completion callback URL
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "mode": mode, "nsfwChecker": nsfwChecker, "callBackUrl": callBackUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncGrokGrokVideo3Max(AsyncTaskCapability):
    """Grok Video — grok-video-3-max.

    ``POST /api/octoway/generator/grok``
    """

    D = Descriptor(id="grok/grok-video-3-max", mode="async", method="POST", path="/api/octoway/generator/grok", query_path="/api/octoway/info/grok?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[str]] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, mode: Optional[str] = None, nsfwChecker: Optional[bool] = None, callBackUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Fixed: grok-video-3-max
            prompt: Video description
            imageUrls: Optional first-frame reference image.
            duration: Fixed 15s (input ignored).
            resolution: 480p / 540p / 720p / 1080p, default 480p.
            aspectRatio: Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9
            mode: fun / normal / spicy (invalid ignored)
            nsfwChecker: Enable NSFW check, default false
            callBackUrl: Completion callback URL
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "mode": mode, "nsfwChecker": nsfwChecker, "callBackUrl": callBackUrl}, extra), request_options)

    async def run(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[str]] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, mode: Optional[str] = None, nsfwChecker: Optional[bool] = None, callBackUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Fixed: grok-video-3-max
            prompt: Video description
            imageUrls: Optional first-frame reference image.
            duration: Fixed 15s (input ignored).
            resolution: 480p / 540p / 720p / 1080p, default 480p.
            aspectRatio: Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9
            mode: fun / normal / spicy (invalid ignored)
            nsfwChecker: Enable NSFW check, default false
            callBackUrl: Completion callback URL
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "mode": mode, "nsfwChecker": nsfwChecker, "callBackUrl": callBackUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncGrokGrokVideo3Pro(AsyncTaskCapability):
    """Grok Video — grok-video-3-pro.

    ``POST /api/octoway/generator/grok``
    """

    D = Descriptor(id="grok/grok-video-3-pro", mode="async", method="POST", path="/api/octoway/generator/grok", query_path="/api/octoway/info/grok?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[str]] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, mode: Optional[str] = None, nsfwChecker: Optional[bool] = None, callBackUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Fixed: grok-video-3-pro
            prompt: Video description
            imageUrls: Optional first-frame reference image.
            duration: Fixed 10s (input ignored).
            resolution: 480p / 540p / 720p / 1080p, default 480p.
            aspectRatio: Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9
            mode: fun / normal / spicy (invalid ignored)
            nsfwChecker: Enable NSFW check, default false
            callBackUrl: Completion callback URL
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "mode": mode, "nsfwChecker": nsfwChecker, "callBackUrl": callBackUrl}, extra), request_options)

    async def run(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[str]] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, mode: Optional[str] = None, nsfwChecker: Optional[bool] = None, callBackUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Fixed: grok-video-3-pro
            prompt: Video description
            imageUrls: Optional first-frame reference image.
            duration: Fixed 10s (input ignored).
            resolution: 480p / 540p / 720p / 1080p, default 480p.
            aspectRatio: Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9
            mode: fun / normal / spicy (invalid ignored)
            nsfwChecker: Enable NSFW check, default false
            callBackUrl: Completion callback URL
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "mode": mode, "nsfwChecker": nsfwChecker, "callBackUrl": callBackUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncHappywanImageToVideo(AsyncTaskCapability):
    """HappyWan Video — Image / First-Last Frame Video.

    ``POST /api/octoway/generator/happywan``
    """

    D = Descriptor(id="happywan/image-to-video", mode="async", method="POST", path="/api/octoway/generator/happywan", query_path="/api/octoway/info/happywan?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: Optional[str] = None, firstFrameUrl: str, lastFrameUrl: Optional[str] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, generateAudio: Optional[bool] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: happywan-1.0 / happywan-1.0-prime (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            firstFrameUrl: First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls
            lastFrameUrl: Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 480P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            generateAudio: Whether to generate audio (optional; only happywan-1.0 / happywan-1.0-prime; omitted = the model's default behaviour; same price with or without audio)
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "generateAudio": generateAudio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options)

    async def run(self, *, model: str, prompt: Optional[str] = None, firstFrameUrl: str, lastFrameUrl: Optional[str] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, generateAudio: Optional[bool] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: happywan-1.0 / happywan-1.0-prime (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            firstFrameUrl: First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls
            lastFrameUrl: Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 480P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            generateAudio: Whether to generate audio (optional; only happywan-1.0 / happywan-1.0-prime; omitted = the model's default behaviour; same price with or without audio)
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "generateAudio": generateAudio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncHappywanReferenceToVideo(AsyncTaskCapability):
    """HappyWan Video — Reference to Video.

    ``POST /api/octoway/generator/happywan``
    """

    D = Descriptor(id="happywan/reference-to-video", mode="async", method="POST", path="/api/octoway/generator/happywan", query_path="/api/octoway/info/happywan?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[Any]] = None, videoUrls: Optional[List[Any]] = None, audioUrls: Optional[List[Any]] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, generateAudio: Optional[bool] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: happywan-1.0 / happywan-1.0-prime (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            imageUrls: Reference image URL array (≤50, publicly reachable); send at least one of imageUrls / videoUrls
            videoUrls: Reference video URL (≤10; only happywan-1.0 / happywan-1.0-prime; billed at the "with reference video" tier)
            audioUrls: Reference audio URL array (≤10, publicly reachable); must be sent together with imageUrls / videoUrls, audio alone cannot drive a video
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 480P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio: 21:9 / 16:9 / 9:16 / 3:2 / 2:3 / 3:4 / 4:3 / 1:1 / adaptive (adaptive = the model picks the frame)
            generateAudio: Whether to generate audio (optional; only happywan-1.0 / happywan-1.0-prime; omitted = the model's default behaviour; same price with or without audio)
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "videoUrls": videoUrls, "audioUrls": audioUrls, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "generateAudio": generateAudio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options)

    async def run(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[Any]] = None, videoUrls: Optional[List[Any]] = None, audioUrls: Optional[List[Any]] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, generateAudio: Optional[bool] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: happywan-1.0 / happywan-1.0-prime (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            imageUrls: Reference image URL array (≤50, publicly reachable); send at least one of imageUrls / videoUrls
            videoUrls: Reference video URL (≤10; only happywan-1.0 / happywan-1.0-prime; billed at the "with reference video" tier)
            audioUrls: Reference audio URL array (≤10, publicly reachable); must be sent together with imageUrls / videoUrls, audio alone cannot drive a video
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 480P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio: 21:9 / 16:9 / 9:16 / 3:2 / 2:3 / 3:4 / 4:3 / 1:1 / adaptive (adaptive = the model picks the frame)
            generateAudio: Whether to generate audio (optional; only happywan-1.0 / happywan-1.0-prime; omitted = the model's default behaviour; same price with or without audio)
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "videoUrls": videoUrls, "audioUrls": audioUrls, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "generateAudio": generateAudio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncHappywanTextToVideo(AsyncTaskCapability):
    """HappyWan Video — Text to Video.

    ``POST /api/octoway/generator/happywan``
    """

    D = Descriptor(id="happywan/text-to-video", mode="async", method="POST", path="/api/octoway/generator/happywan", query_path="/api/octoway/info/happywan?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: str, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, generateAudio: Optional[bool] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: happywan-1.0 / happywan-1.0-prime (see the sub-model table below)
            prompt: Video description (required for text-to-video)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 480P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio: 21:9 / 16:9 / 9:16 / 3:2 / 2:3 / 3:4 / 4:3 / 1:1 / adaptive (adaptive = the model picks the frame)
            generateAudio: Whether to generate audio (optional; only happywan-1.0 / happywan-1.0-prime; omitted = the model's default behaviour; same price with or without audio)
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "generateAudio": generateAudio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options)

    async def run(self, *, model: str, prompt: str, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, generateAudio: Optional[bool] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: happywan-1.0 / happywan-1.0-prime (see the sub-model table below)
            prompt: Video description (required for text-to-video)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 480P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio: 21:9 / 16:9 / 9:16 / 3:2 / 2:3 / 3:4 / 4:3 / 1:1 / adaptive (adaptive = the model picks the frame)
            generateAudio: Whether to generate audio (optional; only happywan-1.0 / happywan-1.0-prime; omitted = the model's default behaviour; same price with or without audio)
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "generateAudio": generateAudio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncHunyuanImage3d(AsyncTaskCapability):
    """Tencent Hunyuan Image · 3D — 3D Model Generation.

    ``POST /api/octoway/generator/hunyuan``
    """

    D = Descriptor(id="hunyuan-image/3d", mode="async", method="POST", path="/api/octoway/generator/hunyuan", query_path="/api/octoway/info/hunyuan?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[Any]] = None, seed: Optional[int] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: hunyuan-3d-3.1 / hunyuan-3d-3.1-geometry
            prompt: Text description (or imageUrls)
            imageUrls: A single reference image (array with 1 item; or prompt)
            seed: Random seed (optional)
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "seed": seed}, extra), request_options)

    async def run(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[Any]] = None, seed: Optional[int] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: hunyuan-3d-3.1 / hunyuan-3d-3.1-geometry
            prompt: Text description (or imageUrls)
            imageUrls: A single reference image (array with 1 item; or prompt)
            seed: Random seed (optional)
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "seed": seed}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncHunyuanImageImageToImage(AsyncTaskCapability):
    """Tencent Hunyuan Image · 3D — Reference to Image.

    ``POST /api/octoway/generator/hunyuan``
    """

    D = Descriptor(id="hunyuan-image/image-to-image", mode="async", method="POST", path="/api/octoway/generator/hunyuan", query_path="/api/octoway/info/hunyuan?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: Optional[str] = None, imageUrls: List[Any], aspectRatio: Optional[str] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: hunyuan-image-3.5-preview / hunyuan-image-3.0
            prompt: Image description (optional)
            imageUrls: Reference image URL array (publicly reachable); limit per the table
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "aspectRatio": aspectRatio, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options)

    async def run(self, *, model: str, prompt: Optional[str] = None, imageUrls: List[Any], aspectRatio: Optional[str] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: hunyuan-image-3.5-preview / hunyuan-image-3.0
            prompt: Image description (optional)
            imageUrls: Reference image URL array (publicly reachable); limit per the table
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "aspectRatio": aspectRatio, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncHunyuanImagePanorama(AsyncTaskCapability):
    """Tencent Hunyuan Image · 3D — Panorama.

    ``POST /api/octoway/generator/hunyuan``
    """

    D = Descriptor(id="hunyuan-image/panorama", mode="async", method="POST", path="/api/octoway/generator/hunyuan", query_path="/api/octoway/info/hunyuan?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: str, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Fixed hunyuan-world-panorama-2.1
            prompt: Scene description
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options)

    async def run(self, *, model: str, prompt: str, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Fixed hunyuan-world-panorama-2.1
            prompt: Scene description
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncHunyuanImageTextToImage(AsyncTaskCapability):
    """Tencent Hunyuan Image · 3D — Text to Image.

    ``POST /api/octoway/generator/hunyuan``
    """

    D = Descriptor(id="hunyuan-image/text-to-image", mode="async", method="POST", path="/api/octoway/generator/hunyuan", query_path="/api/octoway/info/hunyuan?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: str, aspectRatio: Optional[str] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: hunyuan-image-3.5-preview / hunyuan-image-3.0
            prompt: Image description
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "aspectRatio": aspectRatio, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options)

    async def run(self, *, model: str, prompt: str, aspectRatio: Optional[str] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: hunyuan-image-3.5-preview / hunyuan-image-3.0
            prompt: Image description
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "aspectRatio": aspectRatio, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncHunyuanImageToVideo(AsyncTaskCapability):
    """Tencent HunyuanVideo — Image / First-Last Frame Video.

    ``POST /api/octoway/generator/hunyuan``
    """

    D = Descriptor(id="hunyuan/image-to-video", mode="async", method="POST", path="/api/octoway/generator/hunyuan", query_path="/api/octoway/info/hunyuan?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: Optional[str] = None, firstFrameUrl: str, lastFrameUrl: Optional[str] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: hunyuan-video-1.5 (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            firstFrameUrl: First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls
            lastFrameUrl: Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options)

    async def run(self, *, model: str, prompt: Optional[str] = None, firstFrameUrl: str, lastFrameUrl: Optional[str] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: hunyuan-video-1.5 (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            firstFrameUrl: First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls
            lastFrameUrl: Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncHunyuanTextToVideo(AsyncTaskCapability):
    """Tencent HunyuanVideo — Text to Video.

    ``POST /api/octoway/generator/hunyuan``
    """

    D = Descriptor(id="hunyuan/text-to-video", mode="async", method="POST", path="/api/octoway/generator/hunyuan", query_path="/api/octoway/info/hunyuan?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: str, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: hunyuan-video-1.5 (see the sub-model table below)
            prompt: Video description (required for text-to-video)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio, e.g. 16:9 / 9:16 / 1:1
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options)

    async def run(self, *, model: str, prompt: str, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: hunyuan-video-1.5 (see the sub-model table below)
            prompt: Video description (required for text-to-video)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio, e.g. 16:9 / 9:16 / 1:1
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncKlingImageImageToImage(AsyncTaskCapability):
    """Kling Image — Reference to Image.

    ``POST /api/octoway/generator/kling``
    """

    D = Descriptor(id="kling-image/image-to-image", mode="async", method="POST", path="/api/octoway/generator/kling", query_path="/api/octoway/info/kling?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: Optional[str] = None, imageUrls: List[Any], resolution: Optional[str] = None, aspectRatio: Optional[str] = None, numImages: Optional[int] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1
            prompt: Image description (optional)
            imageUrls: Reference image URL array (publicly reachable); limit per the table
            resolution: 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1 (others use the default output and reject it)
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            numImages: Number of images 1-9, billed per image, default 1 (only kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1)
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "resolution": resolution, "aspectRatio": aspectRatio, "numImages": numImages, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options)

    async def run(self, *, model: str, prompt: Optional[str] = None, imageUrls: List[Any], resolution: Optional[str] = None, aspectRatio: Optional[str] = None, numImages: Optional[int] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1
            prompt: Image description (optional)
            imageUrls: Reference image URL array (publicly reachable); limit per the table
            resolution: 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1 (others use the default output and reject it)
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            numImages: Number of images 1-9, billed per image, default 1 (only kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1)
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "resolution": resolution, "aspectRatio": aspectRatio, "numImages": numImages, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncKlingImageTextToImage(AsyncTaskCapability):
    """Kling Image — Text to Image.

    ``POST /api/octoway/generator/kling``
    """

    D = Descriptor(id="kling-image/text-to-image", mode="async", method="POST", path="/api/octoway/generator/kling", query_path="/api/octoway/info/kling?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: str, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, numImages: Optional[int] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1
            prompt: Image description
            resolution: 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1 (others use the default output and reject it)
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            numImages: Number of images 1-9, billed per image, default 1 (only kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1)
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "resolution": resolution, "aspectRatio": aspectRatio, "numImages": numImages, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options)

    async def run(self, *, model: str, prompt: str, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, numImages: Optional[int] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1
            prompt: Image description
            resolution: 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1 (others use the default output and reject it)
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            numImages: Number of images 1-9, billed per image, default 1 (only kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1)
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "resolution": resolution, "aspectRatio": aspectRatio, "numImages": numImages, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncKlingImageToVideo(AsyncTaskCapability):
    """Kling — Image / First-Last Frame Video.

    ``POST /api/octoway/generator/kling``
    """

    D = Descriptor(id="kling/image-to-video", mode="async", method="POST", path="/api/octoway/generator/kling", query_path="/api/octoway/info/kling?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: Optional[str] = None, firstFrameUrl: str, lastFrameUrl: Optional[str] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, generateAudio: Optional[bool] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: kling-3.0-turbo / kling-3.0-omni / kling-3.0 / kling-o1 / kling-2.6 / kling-2.5-turbo / kling-2.1 / kling-2.0 / kling-1.6 (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            firstFrameUrl: First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls
            lastFrameUrl: Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            generateAudio: Whether to generate audio, default false (only kling-3.0-omni / kling-3.0 / kling-2.6; billed at the audio tier)
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "generateAudio": generateAudio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options)

    async def run(self, *, model: str, prompt: Optional[str] = None, firstFrameUrl: str, lastFrameUrl: Optional[str] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, generateAudio: Optional[bool] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: kling-3.0-turbo / kling-3.0-omni / kling-3.0 / kling-o1 / kling-2.6 / kling-2.5-turbo / kling-2.1 / kling-2.0 / kling-1.6 (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            firstFrameUrl: First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls
            lastFrameUrl: Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            generateAudio: Whether to generate audio, default false (only kling-3.0-omni / kling-3.0 / kling-2.6; billed at the audio tier)
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "generateAudio": generateAudio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncKlingReferenceToVideo(AsyncTaskCapability):
    """Kling — Reference to Video.

    ``POST /api/octoway/generator/kling``
    """

    D = Descriptor(id="kling/reference-to-video", mode="async", method="POST", path="/api/octoway/generator/kling", query_path="/api/octoway/info/kling?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[Any]] = None, videoUrls: Optional[List[Any]] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, generateAudio: Optional[bool] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: kling-3.0-turbo / kling-3.0-omni / kling-3.0 / kling-o1 / kling-2.6 / kling-2.5-turbo / kling-2.1 / kling-2.0 / kling-1.6 (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            imageUrls: Reference image URL array (≤7, publicly reachable); send at least one of imageUrls / videoUrls
            videoUrls: Reference video URL (≤1; only kling-3.0-omni / kling-o1; billed at the "with reference video" tier and cannot be combined with audio)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio, e.g. 16:9 / 9:16 / 1:1
            generateAudio: Whether to generate audio, default false (only kling-3.0-omni / kling-3.0 / kling-2.6; billed at the audio tier)
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "videoUrls": videoUrls, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "generateAudio": generateAudio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options)

    async def run(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[Any]] = None, videoUrls: Optional[List[Any]] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, generateAudio: Optional[bool] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: kling-3.0-turbo / kling-3.0-omni / kling-3.0 / kling-o1 / kling-2.6 / kling-2.5-turbo / kling-2.1 / kling-2.0 / kling-1.6 (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            imageUrls: Reference image URL array (≤7, publicly reachable); send at least one of imageUrls / videoUrls
            videoUrls: Reference video URL (≤1; only kling-3.0-omni / kling-o1; billed at the "with reference video" tier and cannot be combined with audio)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio, e.g. 16:9 / 9:16 / 1:1
            generateAudio: Whether to generate audio, default false (only kling-3.0-omni / kling-3.0 / kling-2.6; billed at the audio tier)
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "videoUrls": videoUrls, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "generateAudio": generateAudio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncKlingTextToVideo(AsyncTaskCapability):
    """Kling — Text to Video.

    ``POST /api/octoway/generator/kling``
    """

    D = Descriptor(id="kling/text-to-video", mode="async", method="POST", path="/api/octoway/generator/kling", query_path="/api/octoway/info/kling?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: str, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, generateAudio: Optional[bool] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: kling-3.0-turbo / kling-3.0-omni / kling-3.0 / kling-o1 / kling-2.6 / kling-2.5-turbo / kling-2.1 / kling-2.0 / kling-1.6 (see the sub-model table below)
            prompt: Video description (required for text-to-video)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio, e.g. 16:9 / 9:16 / 1:1
            generateAudio: Whether to generate audio, default false (only kling-3.0-omni / kling-3.0 / kling-2.6; billed at the audio tier)
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "generateAudio": generateAudio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options)

    async def run(self, *, model: str, prompt: str, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, generateAudio: Optional[bool] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: kling-3.0-turbo / kling-3.0-omni / kling-3.0 / kling-o1 / kling-2.6 / kling-2.5-turbo / kling-2.1 / kling-2.0 / kling-1.6 (see the sub-model table below)
            prompt: Video description (required for text-to-video)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio, e.g. 16:9 / 9:16 / 1:1
            generateAudio: Whether to generate audio, default false (only kling-3.0-omni / kling-3.0 / kling-2.6; billed at the audio tier)
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "generateAudio": generateAudio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncLyriaMusic(AsyncTaskCapability):
    """Lyria Music — Generate Music.

    ``POST /api/octoway/generator/lyria``
    """

    D = Descriptor(id="lyria/music", mode="async", method="POST", path="/api/octoway/generator/lyria", query_path="/api/octoway/info/lyria?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: str, lyrics: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: lyria-3.0-clip / lyria-3.0-pro
            prompt: Style / mood / instruments (optional when lyrics is given)
            lyrics: Lyrics (optional); [verse] / [chorus] section tags supported
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "lyrics": lyrics}, extra), request_options)

    async def run(self, *, model: str, prompt: str, lyrics: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: lyria-3.0-clip / lyria-3.0-pro
            prompt: Style / mood / instruments (optional when lyrics is given)
            lyrics: Lyrics (optional); [verse] / [chorus] section tags supported
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "lyrics": lyrics}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncMingmouImageTextToImage(AsyncTaskCapability):
    """Tencent Mingmou Image — Text to Image.

    ``POST /api/octoway/generator/mingmou``
    """

    D = Descriptor(id="mingmou-image/text-to-image", mode="async", method="POST", path="/api/octoway/generator/mingmou", query_path="/api/octoway/info/mingmou?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: str, aspectRatio: Optional[str] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: mingmou-image-1.0
            prompt: Image description
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "aspectRatio": aspectRatio, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options)

    async def run(self, *, model: str, prompt: str, aspectRatio: Optional[str] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: mingmou-image-1.0
            prompt: Image description
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "aspectRatio": aspectRatio, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncMingmouImageToVideo(AsyncTaskCapability):
    """Tencent Mingmou — Image / First-Last Frame Video.

    ``POST /api/octoway/generator/mingmou``
    """

    D = Descriptor(id="mingmou/image-to-video", mode="async", method="POST", path="/api/octoway/generator/mingmou", query_path="/api/octoway/info/mingmou?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: Optional[str] = None, firstFrameUrl: str, lastFrameUrl: Optional[str] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: mingmou-1.0 (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            firstFrameUrl: First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls
            lastFrameUrl: Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options)

    async def run(self, *, model: str, prompt: Optional[str] = None, firstFrameUrl: str, lastFrameUrl: Optional[str] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: mingmou-1.0 (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            firstFrameUrl: First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls
            lastFrameUrl: Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncMingmouTextToVideo(AsyncTaskCapability):
    """Tencent Mingmou — Text to Video.

    ``POST /api/octoway/generator/mingmou``
    """

    D = Descriptor(id="mingmou/text-to-video", mode="async", method="POST", path="/api/octoway/generator/mingmou", query_path="/api/octoway/info/mingmou?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: str, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: mingmou-1.0 (see the sub-model table below)
            prompt: Video description (required for text-to-video)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio, e.g. 16:9 / 9:16 / 1:1
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options)

    async def run(self, *, model: str, prompt: str, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: mingmou-1.0 (see the sub-model table below)
            prompt: Video description (required for text-to-video)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio, e.g. 16:9 / 9:16 / 1:1
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncMinimaxMusicMusic(AsyncTaskCapability):
    """MiniMax Music — Generate Music.

    ``POST /api/octoway/generator/minimax-music``
    """

    D = Descriptor(id="minimax-music/music", mode="async", method="POST", path="/api/octoway/generator/minimax-music", query_path="/api/octoway/info/minimax-music?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: str, lyrics: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: minimax-music-3.0 / minimax-music-2.6 / minimax-music-2.5 / minimax-music-2.0
            prompt: Style / mood / instruments (optional when lyrics is given)
            lyrics: Lyrics (optional); [verse] / [chorus] section tags supported
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "lyrics": lyrics}, extra), request_options)

    async def run(self, *, model: str, prompt: str, lyrics: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: minimax-music-3.0 / minimax-music-2.6 / minimax-music-2.5 / minimax-music-2.0
            prompt: Style / mood / instruments (optional when lyrics is given)
            lyrics: Lyrics (optional); [verse] / [chorus] section tags supported
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "lyrics": lyrics}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncMinimaxCf(AsyncTaskCapability):
    """MiniMax — CF Super-res.

    ``POST /v1/videos``
    """

    D = Descriptor(id="minimax/cf", mode="raw-async", method="POST", path="/v1/videos", query_path="/v1/videos/{id}", content_type="application/json")

    async def submit(self, *, model: Optional[str] = None, workflow_id: str, prompt: str, image_urls: Optional[List[str]] = None, first_image: Optional[str] = None, last_image: Optional[str] = None, ratio: Optional[str] = None, resolution: Optional[str] = None, duration: Optional[int] = None, reference_videos: Optional[List[str]] = None, audio_urls: Optional[List[str]] = None, prompt_enhance: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Fixed minimax-h3
            workflow_id: Workflow; 1 of 3 on this page: cf-multi-reference / cf-mj / cf-fl2v. See the table below for what each does; none of these can be inferred from inputs — you must set it explicitly
            prompt: Required. Text description (the new engine always requires prompt — including image-to-video and first/last-frame, e.g. "gentle camera push-in, soft light")
            image_urls: Reference image URLs, up to 9 (alias: images). Only for cf-multi-reference / cf-mj, where it is required; not accepted by cf-fl2v
            first_image: First-frame keyframe image URL (alias: first_frame_image). Only for cf-fl2v, where it is required
            last_image: Last-frame keyframe image URL (optional, alias: last_frame_image). Only for cf-fl2v; must accompany first_image — passing last only returns invalid_request
            ratio: Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (ratio x resolution tier determine the output size; see the size table)
            resolution: Resolution tier (CF super-res workflow): 2K / 4K, default 2K (480P/768P/1080P not accepted); priced above the standard tiers — see the pricing page
            duration: Duration (sec) integer 4-15, default 4 (alias: seconds); cf-fl2v caps at 10 seconds
            reference_videos: Reference video URLs, up to 3, as motion/style reference (alias: reference_video). Only for cf-multi-reference / cf-mj
            audio_urls: Audio URLs, up to 3, for audio-guided generation (alias: reference_audios). Only for cf-multi-reference / cf-mj
            prompt_enhance: Prompt enhancement (optional, boolean); defaults to on if omitted
        """
        return await self._submit(clean({"model": model, "workflow_id": workflow_id, "prompt": prompt, "image_urls": image_urls, "first_image": first_image, "last_image": last_image, "ratio": ratio, "resolution": resolution, "duration": duration, "reference_videos": reference_videos, "audio_urls": audio_urls, "prompt_enhance": prompt_enhance}, extra), request_options)

    async def run(self, *, model: Optional[str] = None, workflow_id: str, prompt: str, image_urls: Optional[List[str]] = None, first_image: Optional[str] = None, last_image: Optional[str] = None, ratio: Optional[str] = None, resolution: Optional[str] = None, duration: Optional[int] = None, reference_videos: Optional[List[str]] = None, audio_urls: Optional[List[str]] = None, prompt_enhance: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Fixed minimax-h3
            workflow_id: Workflow; 1 of 3 on this page: cf-multi-reference / cf-mj / cf-fl2v. See the table below for what each does; none of these can be inferred from inputs — you must set it explicitly
            prompt: Required. Text description (the new engine always requires prompt — including image-to-video and first/last-frame, e.g. "gentle camera push-in, soft light")
            image_urls: Reference image URLs, up to 9 (alias: images). Only for cf-multi-reference / cf-mj, where it is required; not accepted by cf-fl2v
            first_image: First-frame keyframe image URL (alias: first_frame_image). Only for cf-fl2v, where it is required
            last_image: Last-frame keyframe image URL (optional, alias: last_frame_image). Only for cf-fl2v; must accompany first_image — passing last only returns invalid_request
            ratio: Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (ratio x resolution tier determine the output size; see the size table)
            resolution: Resolution tier (CF super-res workflow): 2K / 4K, default 2K (480P/768P/1080P not accepted); priced above the standard tiers — see the pricing page
            duration: Duration (sec) integer 4-15, default 4 (alias: seconds); cf-fl2v caps at 10 seconds
            reference_videos: Reference video URLs, up to 3, as motion/style reference (alias: reference_video). Only for cf-multi-reference / cf-mj
            audio_urls: Audio URLs, up to 3, for audio-guided generation (alias: reference_audios). Only for cf-multi-reference / cf-mj
            prompt_enhance: Prompt enhancement (optional, boolean); defaults to on if omitted
        """
        return await self._run(
            clean({"model": model, "workflow_id": workflow_id, "prompt": prompt, "image_urls": image_urls, "first_image": first_image, "last_image": last_image, "ratio": ratio, "resolution": resolution, "duration": duration, "reference_videos": reference_videos, "audio_urls": audio_urls, "prompt_enhance": prompt_enhance}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncMinimaxFl2v(AsyncTaskCapability):
    """MiniMax — First/Last Frame Video.

    ``POST /v1/videos``
    """

    D = Descriptor(id="minimax/fl2v", mode="raw-async", method="POST", path="/v1/videos", query_path="/v1/videos/{id}", content_type="application/json")

    async def submit(self, *, model: Optional[str] = None, workflow_id: Optional[str] = None, prompt: str, first_image: str, last_image: Optional[str] = None, ratio: Optional[str] = None, resolution: Optional[str] = None, duration: Optional[int] = None, prompt_enhance: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Fixed minimax-h3
            workflow_id: Workflow; this page uses fl2v (omit to infer from inputs: first_image->fl2v, image_urls->multi-reference, none->text-to-video; CF super-res / 4-image / flexible-multi-ref / MJ cannot be inferred and must be set explicitly)
            prompt: Required. Text description (the new engine always requires prompt — including image-to-video and first/last-frame, e.g. "gentle camera push-in, soft light")
            first_image: First-frame keyframe image URL (required, alias: first_frame_image); first-only pins the opening frame, the model free-runs the ending
            last_image: Last-frame keyframe image URL (optional, alias: last_frame_image); must accompany first_image — passing last only returns invalid_request
            ratio: Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (ratio x resolution tier determine the output size; see the size table)
            resolution: Resolution tier (case-insensitive): 480P / 768P / 1080P, default 1080P; the unit price varies by tier — see the pricing page
            duration: Duration (sec) integer 4~10, default 4 (alias: seconds)
            prompt_enhance: Prompt enhancement (optional, boolean); defaults to on if omitted
        """
        return await self._submit(clean({"model": model, "workflow_id": workflow_id, "prompt": prompt, "first_image": first_image, "last_image": last_image, "ratio": ratio, "resolution": resolution, "duration": duration, "prompt_enhance": prompt_enhance}, extra), request_options)

    async def run(self, *, model: Optional[str] = None, workflow_id: Optional[str] = None, prompt: str, first_image: str, last_image: Optional[str] = None, ratio: Optional[str] = None, resolution: Optional[str] = None, duration: Optional[int] = None, prompt_enhance: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Fixed minimax-h3
            workflow_id: Workflow; this page uses fl2v (omit to infer from inputs: first_image->fl2v, image_urls->multi-reference, none->text-to-video; CF super-res / 4-image / flexible-multi-ref / MJ cannot be inferred and must be set explicitly)
            prompt: Required. Text description (the new engine always requires prompt — including image-to-video and first/last-frame, e.g. "gentle camera push-in, soft light")
            first_image: First-frame keyframe image URL (required, alias: first_frame_image); first-only pins the opening frame, the model free-runs the ending
            last_image: Last-frame keyframe image URL (optional, alias: last_frame_image); must accompany first_image — passing last only returns invalid_request
            ratio: Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (ratio x resolution tier determine the output size; see the size table)
            resolution: Resolution tier (case-insensitive): 480P / 768P / 1080P, default 1080P; the unit price varies by tier — see the pricing page
            duration: Duration (sec) integer 4~10, default 4 (alias: seconds)
            prompt_enhance: Prompt enhancement (optional, boolean); defaults to on if omitted
        """
        return await self._run(
            clean({"model": model, "workflow_id": workflow_id, "prompt": prompt, "first_image": first_image, "last_image": last_image, "ratio": ratio, "resolution": resolution, "duration": duration, "prompt_enhance": prompt_enhance}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncMinimaxLhMultiReference(AsyncTaskCapability):
    """MiniMax — Flexible Multi-reference.

    ``POST /v1/videos``
    """

    D = Descriptor(id="minimax/lh-multi-reference", mode="raw-async", method="POST", path="/v1/videos", query_path="/v1/videos/{id}", content_type="application/json")

    async def submit(self, *, model: Optional[str] = None, workflow_id: Optional[str] = None, prompt: str, image_urls: List[str], ratio: Optional[str] = None, resolution: Optional[str] = None, duration: Optional[int] = None, prompt_enhance: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Fixed minimax-h3
            workflow_id: Workflow; this page uses lh-multi-reference (omit to infer from inputs: first_image->fl2v, image_urls->multi-reference, none->text-to-video; CF super-res / 4-image / flexible-multi-ref / MJ cannot be inferred and must be set explicitly)
            prompt: Required. Text description (the new engine always requires prompt — including image-to-video and first/last-frame, e.g. "gentle camera push-in, soft light")
            image_urls: Reference image URLs, up to 4 (alias: images)
            ratio: Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (ratio x resolution tier determine the output size; see the size table)
            resolution: Resolution tier (case-insensitive): 480P / 768P, default 768P; the unit price varies by tier — see the pricing page
            duration: Duration (sec) integer 4~10, default 4 (alias: seconds)
            prompt_enhance: Prompt enhancement (optional, boolean); defaults to on if omitted
        """
        return await self._submit(clean({"model": model, "workflow_id": workflow_id, "prompt": prompt, "image_urls": image_urls, "ratio": ratio, "resolution": resolution, "duration": duration, "prompt_enhance": prompt_enhance}, extra), request_options)

    async def run(self, *, model: Optional[str] = None, workflow_id: Optional[str] = None, prompt: str, image_urls: List[str], ratio: Optional[str] = None, resolution: Optional[str] = None, duration: Optional[int] = None, prompt_enhance: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Fixed minimax-h3
            workflow_id: Workflow; this page uses lh-multi-reference (omit to infer from inputs: first_image->fl2v, image_urls->multi-reference, none->text-to-video; CF super-res / 4-image / flexible-multi-ref / MJ cannot be inferred and must be set explicitly)
            prompt: Required. Text description (the new engine always requires prompt — including image-to-video and first/last-frame, e.g. "gentle camera push-in, soft light")
            image_urls: Reference image URLs, up to 4 (alias: images)
            ratio: Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (ratio x resolution tier determine the output size; see the size table)
            resolution: Resolution tier (case-insensitive): 480P / 768P, default 768P; the unit price varies by tier — see the pricing page
            duration: Duration (sec) integer 4~10, default 4 (alias: seconds)
            prompt_enhance: Prompt enhancement (optional, boolean); defaults to on if omitted
        """
        return await self._run(
            clean({"model": model, "workflow_id": workflow_id, "prompt": prompt, "image_urls": image_urls, "ratio": ratio, "resolution": resolution, "duration": duration, "prompt_enhance": prompt_enhance}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncMinimaxMultiReference(AsyncTaskCapability):
    """MiniMax — Multi-image Reference.

    ``POST /v1/videos``
    """

    D = Descriptor(id="minimax/multi-reference", mode="raw-async", method="POST", path="/v1/videos", query_path="/v1/videos/{id}", content_type="application/json")

    async def submit(self, *, model: Optional[str] = None, workflow_id: Optional[str] = None, prompt: str, image_urls: List[str], ratio: Optional[str] = None, resolution: Optional[str] = None, duration: Optional[int] = None, reference_videos: Optional[List[str]] = None, audio_urls: Optional[List[str]] = None, prompt_enhance: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Fixed minimax-h3
            workflow_id: Workflow; 1 of 3 on this page: multi-reference / multi-reference-4 / mj. See the table below for what each does; omit it and inputs are inferred as multi-reference; the other values must be set explicitly
            prompt: Required. Text description (the new engine always requires prompt — including image-to-video and first/last-frame, e.g. "gentle camera push-in, soft light")
            image_urls: Reference image URLs, up to 9 (alias: images)
            ratio: Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (ratio x resolution tier determine the output size; see the size table)
            resolution: Resolution tier (case-insensitive): 480P / 768P / 1080P, default 1080P; the unit price varies by tier — see the pricing page
            duration: Duration (sec) integer 4~15, default 4 (alias: seconds)
            reference_videos: Reference video URLs, up to 3, as motion/style reference (aliases: reference_video (single) / video_urls / videos)
            audio_urls: Audio URLs, up to 3, for audio-guided generation (alias: reference_audios)
            prompt_enhance: Prompt enhancement (optional, boolean); defaults to on if omitted
        """
        return await self._submit(clean({"model": model, "workflow_id": workflow_id, "prompt": prompt, "image_urls": image_urls, "ratio": ratio, "resolution": resolution, "duration": duration, "reference_videos": reference_videos, "audio_urls": audio_urls, "prompt_enhance": prompt_enhance}, extra), request_options)

    async def run(self, *, model: Optional[str] = None, workflow_id: Optional[str] = None, prompt: str, image_urls: List[str], ratio: Optional[str] = None, resolution: Optional[str] = None, duration: Optional[int] = None, reference_videos: Optional[List[str]] = None, audio_urls: Optional[List[str]] = None, prompt_enhance: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Fixed minimax-h3
            workflow_id: Workflow; 1 of 3 on this page: multi-reference / multi-reference-4 / mj. See the table below for what each does; omit it and inputs are inferred as multi-reference; the other values must be set explicitly
            prompt: Required. Text description (the new engine always requires prompt — including image-to-video and first/last-frame, e.g. "gentle camera push-in, soft light")
            image_urls: Reference image URLs, up to 9 (alias: images)
            ratio: Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (ratio x resolution tier determine the output size; see the size table)
            resolution: Resolution tier (case-insensitive): 480P / 768P / 1080P, default 1080P; the unit price varies by tier — see the pricing page
            duration: Duration (sec) integer 4~15, default 4 (alias: seconds)
            reference_videos: Reference video URLs, up to 3, as motion/style reference (aliases: reference_video (single) / video_urls / videos)
            audio_urls: Audio URLs, up to 3, for audio-guided generation (alias: reference_audios)
            prompt_enhance: Prompt enhancement (optional, boolean); defaults to on if omitted
        """
        return await self._run(
            clean({"model": model, "workflow_id": workflow_id, "prompt": prompt, "image_urls": image_urls, "ratio": ratio, "resolution": resolution, "duration": duration, "reference_videos": reference_videos, "audio_urls": audio_urls, "prompt_enhance": prompt_enhance}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncMinimaxTextToVideo(AsyncTaskCapability):
    """MiniMax — Text to Video.

    ``POST /v1/videos``
    """

    D = Descriptor(id="minimax/text-to-video", mode="raw-async", method="POST", path="/v1/videos", query_path="/v1/videos/{id}", content_type="application/json")

    async def submit(self, *, model: Optional[str] = None, workflow_id: Optional[str] = None, prompt: str, ratio: Optional[str] = None, resolution: Optional[str] = None, duration: Optional[int] = None, prompt_enhance: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Fixed minimax-h3
            workflow_id: Workflow; this page uses text-to-video (omit to infer from inputs: first_image->fl2v, image_urls->multi-reference, none->text-to-video; CF super-res / 4-image / flexible-multi-ref / MJ cannot be inferred and must be set explicitly)
            prompt: Required. Text description (the new engine always requires prompt — including image-to-video and first/last-frame, e.g. "gentle camera push-in, soft light")
            ratio: Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (ratio x resolution tier determine the output size; see the size table)
            resolution: Resolution tier (case-insensitive): 480P / 768P / 1080P, default 1080P; the unit price varies by tier — see the pricing page
            duration: Duration (sec) integer 4~15, default 4 (alias: seconds)
            prompt_enhance: Prompt enhancement (optional, boolean); defaults to on if omitted
        """
        return await self._submit(clean({"model": model, "workflow_id": workflow_id, "prompt": prompt, "ratio": ratio, "resolution": resolution, "duration": duration, "prompt_enhance": prompt_enhance}, extra), request_options)

    async def run(self, *, model: Optional[str] = None, workflow_id: Optional[str] = None, prompt: str, ratio: Optional[str] = None, resolution: Optional[str] = None, duration: Optional[int] = None, prompt_enhance: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Fixed minimax-h3
            workflow_id: Workflow; this page uses text-to-video (omit to infer from inputs: first_image->fl2v, image_urls->multi-reference, none->text-to-video; CF super-res / 4-image / flexible-multi-ref / MJ cannot be inferred and must be set explicitly)
            prompt: Required. Text description (the new engine always requires prompt — including image-to-video and first/last-frame, e.g. "gentle camera push-in, soft light")
            ratio: Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (ratio x resolution tier determine the output size; see the size table)
            resolution: Resolution tier (case-insensitive): 480P / 768P / 1080P, default 1080P; the unit price varies by tier — see the pricing page
            duration: Duration (sec) integer 4~15, default 4 (alias: seconds)
            prompt_enhance: Prompt enhancement (optional, boolean); defaults to on if omitted
        """
        return await self._run(
            clean({"model": model, "workflow_id": workflow_id, "prompt": prompt, "ratio": ratio, "resolution": resolution, "duration": duration, "prompt_enhance": prompt_enhance}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncMjTextToImage(AsyncTaskCapability):
    """Midjourney — Text to Image.

    ``POST /api/octoway/generator/mj``
    """

    D = Descriptor(id="mj/text-to-image", mode="async", method="POST", path="/api/octoway/generator/mj", query_path="/api/octoway/info/mj?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: str, aspectRatio: Optional[str] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: mj-v8.2 / mj-v8.1 / mj-v7 / mj-niji7
            prompt: Image description
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "aspectRatio": aspectRatio, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options)

    async def run(self, *, model: str, prompt: str, aspectRatio: Optional[str] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: mj-v8.2 / mj-v8.1 / mj-v7 / mj-niji7
            prompt: Image description
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "aspectRatio": aspectRatio, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncMurekaMusic(AsyncTaskCapability):
    """Mureka Music — Generate Music.

    ``POST /api/octoway/generator/mureka``
    """

    D = Descriptor(id="mureka/music", mode="async", method="POST", path="/api/octoway/generator/mureka", query_path="/api/octoway/info/mureka?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: str, lyrics: str, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: mureka-song-9 / mureka-song-8
            prompt: Style / mood / instruments (optional when lyrics is given)
            lyrics: Lyrics (required; generation fails without lyrics); [verse] / [chorus] section tags supported
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "lyrics": lyrics}, extra), request_options)

    async def run(self, *, model: str, prompt: str, lyrics: str, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: mureka-song-9 / mureka-song-8
            prompt: Style / mood / instruments (optional when lyrics is given)
            lyrics: Lyrics (required; generation fails without lyrics); [verse] / [chorus] section tags supported
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "lyrics": lyrics}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncNanoImageToImage(AsyncTaskCapability):
    """Nano Banana — Image to Image.

    ``POST /api/octoway/generator/nano``
    """

    D = Descriptor(id="nano/image-to-image", mode="async", method="POST", path="/api/octoway/generator/nano", query_path="/api/octoway/info/nano?id={id}", content_type="application/json")

    async def submit(self, *, model: Optional[str] = None, prompt: str, filesUrl: List[str], numImages: Optional[int] = None, aspectRatio: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Same as above
            prompt: Image description
            filesUrl: Reference image URL(s)
            numImages: Number of images 1-4
            aspectRatio: Output ratio
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "filesUrl": filesUrl, "numImages": numImages, "aspectRatio": aspectRatio}, extra), request_options)

    async def run(self, *, model: Optional[str] = None, prompt: str, filesUrl: List[str], numImages: Optional[int] = None, aspectRatio: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Same as above
            prompt: Image description
            filesUrl: Reference image URL(s)
            numImages: Number of images 1-4
            aspectRatio: Output ratio
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "filesUrl": filesUrl, "numImages": numImages, "aspectRatio": aspectRatio}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncNanoSyncCall(AsyncDirectCapability):
    """Nano Banana — Synchronous call (Gemini protocol).

    ``POST /v1beta/models/{model}:generateContent``
    """

    D = Descriptor(id="nano/sync-call", mode="sync", method="POST", path="/v1beta/models/{model}:generateContent", content_type="application/json", path_vars=("model",))

    async def run(self, *, model: str, contents: List[Any], generationConfig: Dict[str, Any], request_options: Optional[RequestOptions] = None, **extra: Any) -> Any:
        """Send the request and return the result directly (no polling).

        Args:
            model: Model id in the URL path (tier mapping): gemini-2.5-flash-image (Nano, 1K) / gemini-3-pro-image-preview (Nano Pro, 1K/2K/4K) / gemini-3.1-flash-image-preview (Nano 2, 1K/2K/4K)
            contents: Native Gemini contents array; each item has role and parts[]. Text-to-image usually needs a single role="user" item.
            generationConfig: Generation config object; see the sub-fields below
        """
        return await self._run(clean({"model": model, "contents": contents, "generationConfig": generationConfig}, extra), request_options)


class AsyncNanoSyncCallMultipart(AsyncDirectCapability):
    """Nano Banana — multipart form upload (text-to-image / image-to-image).

    ``POST /v1beta/models/{model}:generateContent``
    """

    D = Descriptor(id="nano/sync-call#multipart", mode="sync", method="POST", path="/v1beta/models/{model}:generateContent", content_type="multipart/form-data", path_vars=("model",), file_fields=("image",))

    async def run(self, *, model: str, prompt: str, image: Optional[Uploadable] = None, n: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Any:
        """Send the request and return the result directly (no polling).

        Args:
            model: Model id in the URL path (tier mapping): gemini-2.5-flash-image (Nano, 1K) / gemini-3-pro-image-preview (Nano Pro, 1K/2K/4K) / gemini-3.1-flash-image-preview (Nano 2). model comes from the URL path only, never a form field.
            prompt: Text prompt: describes the image for text-to-image, or the edit instruction for image-to-image
            image: Reference image file (for image-to-image). Repeat the field for up to 4 images: -F image=@a.png -F image=@b.png; omit for text-to-image. png / jpg / webp
            n: Number of images, max 4 (maps to generationConfig.candidateCount), default 1; charged per image (xN) and settled by the number of successful images
        """
        return await self._run(clean({"model": model, "prompt": prompt, "image": image, "n": n}, extra), request_options)


class AsyncNanoTextToImage(AsyncTaskCapability):
    """Nano Banana — Text to Image.

    ``POST /api/octoway/generator/nano``
    """

    D = Descriptor(id="nano/text-to-image", mode="async", method="POST", path="/api/octoway/generator/nano", query_path="/api/octoway/info/nano?id={id}", content_type="application/json")

    async def submit(self, *, model: Optional[str] = None, prompt: str, numImages: Optional[int] = None, aspectRatio: Optional[str] = None, resolution: Optional[str] = None, outputFormat: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: nano-banana / -pro / -2 / -2.1, default nano-banana
            prompt: Image description
            numImages: Number of images 1-4, default 1
            aspectRatio: Output ratio (banana/pro: 21:9 1:1 4:3 3:2 2:3 5:4 4:5 3:4 16:9 9:16 auto; nano-banana-2 / nano-banana-2.1 also 1:4 1:8 4:1 8:1, and on nano-banana-2.1 those four are 1K only)
            resolution: Resolution: 1K / 2K / 4K, default 1K (nano-banana standard is 1K only; nano-banana-pro / nano-banana-2 / nano-banana-2.1 support 2K/4K)
            outputFormat: Output format (optional)
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "numImages": numImages, "aspectRatio": aspectRatio, "resolution": resolution, "outputFormat": outputFormat}, extra), request_options)

    async def run(self, *, model: Optional[str] = None, prompt: str, numImages: Optional[int] = None, aspectRatio: Optional[str] = None, resolution: Optional[str] = None, outputFormat: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: nano-banana / -pro / -2 / -2.1, default nano-banana
            prompt: Image description
            numImages: Number of images 1-4, default 1
            aspectRatio: Output ratio (banana/pro: 21:9 1:1 4:3 3:2 2:3 5:4 4:5 3:4 16:9 9:16 auto; nano-banana-2 / nano-banana-2.1 also 1:4 1:8 4:1 8:1, and on nano-banana-2.1 those four are 1K only)
            resolution: Resolution: 1K / 2K / 4K, default 1K (nano-banana standard is 1K only; nano-banana-pro / nano-banana-2 / nano-banana-2.1 support 2K/4K)
            outputFormat: Output format (optional)
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "numImages": numImages, "aspectRatio": aspectRatio, "resolution": resolution, "outputFormat": outputFormat}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncPixverseImageToVideo(AsyncTaskCapability):
    """PixVerse — Image / First-Last Frame Video.

    ``POST /api/octoway/generator/pixverse``
    """

    D = Descriptor(id="pixverse/image-to-video", mode="async", method="POST", path="/api/octoway/generator/pixverse", query_path="/api/octoway/info/pixverse?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: Optional[str] = None, firstFrameUrl: str, lastFrameUrl: Optional[str] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, generateAudio: Optional[bool] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: pixverse-v5.6 / pixverse-v6 / pixverse-c1 (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            firstFrameUrl: First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls
            lastFrameUrl: Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            generateAudio: Whether to generate audio, default false (only pixverse-v6 / pixverse-c1; billed at the audio tier)
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "generateAudio": generateAudio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options)

    async def run(self, *, model: str, prompt: Optional[str] = None, firstFrameUrl: str, lastFrameUrl: Optional[str] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, generateAudio: Optional[bool] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: pixverse-v5.6 / pixverse-v6 / pixverse-c1 (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            firstFrameUrl: First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls
            lastFrameUrl: Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            generateAudio: Whether to generate audio, default false (only pixverse-v6 / pixverse-c1; billed at the audio tier)
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "generateAudio": generateAudio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncPixverseTextToVideo(AsyncTaskCapability):
    """PixVerse — Text to Video.

    ``POST /api/octoway/generator/pixverse``
    """

    D = Descriptor(id="pixverse/text-to-video", mode="async", method="POST", path="/api/octoway/generator/pixverse", query_path="/api/octoway/info/pixverse?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: str, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, generateAudio: Optional[bool] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: pixverse-v5.6 / pixverse-v6 / pixverse-c1 (see the sub-model table below)
            prompt: Video description (required for text-to-video)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio, e.g. 16:9 / 9:16 / 1:1
            generateAudio: Whether to generate audio, default false (only pixverse-v6 / pixverse-c1; billed at the audio tier)
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "generateAudio": generateAudio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options)

    async def run(self, *, model: str, prompt: str, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, generateAudio: Optional[bool] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: pixverse-v5.6 / pixverse-v6 / pixverse-c1 (see the sub-model table below)
            prompt: Video description (required for text-to-video)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio, e.g. 16:9 / 9:16 / 1:1
            generateAudio: Whether to generate audio, default false (only pixverse-v6 / pixverse-c1; billed at the audio tier)
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "generateAudio": generateAudio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncQwenAsrFastRecognition(AsyncTaskCapability):
    """Qwen ASR — Fast Recognition (Text).

    ``POST /api/octoway/generator/qwen``
    """

    D = Descriptor(id="qwen-asr/fast-recognition", mode="async", method="POST", path="/api/octoway/generator/qwen", query_path="/api/octoway/info/qwen?id={id}", content_type="application/json")

    async def submit(self, *, model: str, audioUrl: str, duration: int, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: qwen3-asr-flash
            audioUrl: Input audio file URL (replaces prompt; ASR has no prompt).
            duration: ⚠️ Input audio duration in seconds — drives billing. Default 5; always pass the real length or billing is badly underestimated.
            webhookUrl: Completion webhook URL (optional).
        """
        return await self._submit(clean({"model": model, "audioUrl": audioUrl, "duration": duration, "webhookUrl": webhookUrl}, extra), request_options)

    async def run(self, *, model: str, audioUrl: str, duration: int, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: qwen3-asr-flash
            audioUrl: Input audio file URL (replaces prompt; ASR has no prompt).
            duration: ⚠️ Input audio duration in seconds — drives billing. Default 5; always pass the real length or billing is badly underestimated.
            webhookUrl: Completion webhook URL (optional).
        """
        return await self._run(
            clean({"model": model, "audioUrl": audioUrl, "duration": duration, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncQwenAsrFileTranscription(AsyncTaskCapability):
    """Qwen ASR — File Transcription.

    ``POST /api/octoway/generator/qwen``
    """

    D = Descriptor(id="qwen-asr/file-transcription", mode="async", method="POST", path="/api/octoway/generator/qwen", query_path="/api/octoway/info/qwen?id={id}", content_type="application/json")

    async def submit(self, *, model: str, audioUrl: str, duration: int, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: fun-asr / fun-asr-mtl (multilingual) / qwen3-asr-flash-filetrans
            audioUrl: Input audio file URL (replaces prompt; ASR has no prompt).
            duration: ⚠️ Input audio duration in seconds — drives billing. Default 5; always pass the real length or billing is badly underestimated.
            webhookUrl: Completion webhook URL (optional).
        """
        return await self._submit(clean({"model": model, "audioUrl": audioUrl, "duration": duration, "webhookUrl": webhookUrl}, extra), request_options)

    async def run(self, *, model: str, audioUrl: str, duration: int, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: fun-asr / fun-asr-mtl (multilingual) / qwen3-asr-flash-filetrans
            audioUrl: Input audio file URL (replaces prompt; ASR has no prompt).
            duration: ⚠️ Input audio duration in seconds — drives billing. Default 5; always pass the real length or billing is badly underestimated.
            webhookUrl: Completion webhook URL (optional).
        """
        return await self._run(
            clean({"model": model, "audioUrl": audioUrl, "duration": duration, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncQwenVideoImageToVideo(AsyncTaskCapability):
    """Qwen Video — Image to Video.

    ``POST /api/octoway/generator/qwen``
    """

    D = Descriptor(id="qwen-video/image-to-video", mode="async", method="POST", path="/api/octoway/generator/qwen", query_path="/api/octoway/info/qwen?id={id}", content_type="application/json")

    async def submit(self, *, model: str, imageUrls: List[str], lastFrameUrl: Optional[str] = None, prompt: Optional[str] = None, duration: Optional[int] = None, aspectRatio: Optional[str] = None, audio: Optional[bool] = None, audioUrl: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: wan2.7-i2v / wan2.5-i2v-preview (audio on by default) / happyhorse-1.0-i2v / happyhorse-1.1-i2v / wan3.0-video / wan3.0-video-prime (all-in-one: pass imageUrls for image-to-video, lastFrameUrl for keyframes) / vidu/viduq3-pro_img2video (account not enabled, currently unavailable)
            imageUrls: Input image URL(s), usually first image is used as the first frame. Note: jpg / png only, no webp. For wan2.7-i2v continuation the first item may be a .mp4/.mov clip.
            lastFrameUrl: Last frame URL (wan2.7-i2v first+last frame / continuation end frame)
            prompt: Motion / camera prompt
            duration: Duration in seconds, default 5, affects billing; wan2.5-preview only 5 / 10; happyhorse 3-15; wan3.0-video/prime 2-30 (pass -1 for smart duration)
            aspectRatio: Ratio / resolution mapping: 16:9 and 9:16 usually map to 1080P; 1:1 maps to 720P; 4:3/3:4 map to 480P
            audio: Generate video with audio when supported
            audioUrl: Optional audio URL
            webhookUrl: Completion webhook URL
        """
        return await self._submit(clean({"model": model, "imageUrls": imageUrls, "lastFrameUrl": lastFrameUrl, "prompt": prompt, "duration": duration, "aspectRatio": aspectRatio, "audio": audio, "audioUrl": audioUrl, "webhookUrl": webhookUrl}, extra), request_options)

    async def run(self, *, model: str, imageUrls: List[str], lastFrameUrl: Optional[str] = None, prompt: Optional[str] = None, duration: Optional[int] = None, aspectRatio: Optional[str] = None, audio: Optional[bool] = None, audioUrl: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: wan2.7-i2v / wan2.5-i2v-preview (audio on by default) / happyhorse-1.0-i2v / happyhorse-1.1-i2v / wan3.0-video / wan3.0-video-prime (all-in-one: pass imageUrls for image-to-video, lastFrameUrl for keyframes) / vidu/viduq3-pro_img2video (account not enabled, currently unavailable)
            imageUrls: Input image URL(s), usually first image is used as the first frame. Note: jpg / png only, no webp. For wan2.7-i2v continuation the first item may be a .mp4/.mov clip.
            lastFrameUrl: Last frame URL (wan2.7-i2v first+last frame / continuation end frame)
            prompt: Motion / camera prompt
            duration: Duration in seconds, default 5, affects billing; wan2.5-preview only 5 / 10; happyhorse 3-15; wan3.0-video/prime 2-30 (pass -1 for smart duration)
            aspectRatio: Ratio / resolution mapping: 16:9 and 9:16 usually map to 1080P; 1:1 maps to 720P; 4:3/3:4 map to 480P
            audio: Generate video with audio when supported
            audioUrl: Optional audio URL
            webhookUrl: Completion webhook URL
        """
        return await self._run(
            clean({"model": model, "imageUrls": imageUrls, "lastFrameUrl": lastFrameUrl, "prompt": prompt, "duration": duration, "aspectRatio": aspectRatio, "audio": audio, "audioUrl": audioUrl, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncQwenVideoReferenceToVideo(AsyncTaskCapability):
    """Qwen Video — Reference to Video.

    ``POST /api/octoway/generator/qwen``
    """

    D = Descriptor(id="qwen-video/reference-to-video", mode="async", method="POST", path="/api/octoway/generator/qwen", query_path="/api/octoway/info/qwen?id={id}", content_type="application/json")

    async def submit(self, *, model: str, imageUrls: List[str], prompt: Optional[str] = None, duration: Optional[int] = None, aspectRatio: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: wan2.7-r2v / happyhorse-1.0-r2v / happyhorse-1.1-r2v / wan3.0-video / wan3.0-video-prime (all-in-one: pass reference imageUrls for reference-to-video)
            imageUrls: Reference image URL(s). Note: jpg / png only, no webp. happyhorse accepts 1-9 images; reference the Nth with [Image N] in the prompt
            prompt: Video prompt / guidance instruction
            duration: Duration in seconds, default 5, affects billing; happyhorse 3-15; wan3.0-video/prime 2-30 (pass -1 for smart duration)
            aspectRatio: Ratio / resolution mapping; happyhorse also supports 4:5 / 5:4 / 9:21 / 21:9
            webhookUrl: Completion webhook URL
        """
        return await self._submit(clean({"model": model, "imageUrls": imageUrls, "prompt": prompt, "duration": duration, "aspectRatio": aspectRatio, "webhookUrl": webhookUrl}, extra), request_options)

    async def run(self, *, model: str, imageUrls: List[str], prompt: Optional[str] = None, duration: Optional[int] = None, aspectRatio: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: wan2.7-r2v / happyhorse-1.0-r2v / happyhorse-1.1-r2v / wan3.0-video / wan3.0-video-prime (all-in-one: pass reference imageUrls for reference-to-video)
            imageUrls: Reference image URL(s). Note: jpg / png only, no webp. happyhorse accepts 1-9 images; reference the Nth with [Image N] in the prompt
            prompt: Video prompt / guidance instruction
            duration: Duration in seconds, default 5, affects billing; happyhorse 3-15; wan3.0-video/prime 2-30 (pass -1 for smart duration)
            aspectRatio: Ratio / resolution mapping; happyhorse also supports 4:5 / 5:4 / 9:21 / 21:9
            webhookUrl: Completion webhook URL
        """
        return await self._run(
            clean({"model": model, "imageUrls": imageUrls, "prompt": prompt, "duration": duration, "aspectRatio": aspectRatio, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncQwenVideoTextToVideo(AsyncTaskCapability):
    """Qwen Video — Text to Video.

    ``POST /api/octoway/generator/qwen``
    """

    D = Descriptor(id="qwen-video/text-to-video", mode="async", method="POST", path="/api/octoway/generator/qwen", query_path="/api/octoway/info/qwen?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: str, duration: Optional[int] = None, aspectRatio: Optional[str] = None, negativePrompt: Optional[str] = None, promptExtend: Optional[bool] = None, audioUrl: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: wan2.7-t2v / wan2.5-t2v-preview / happyhorse-1.0-t2v / happyhorse-1.1-t2v / wan3.0-video / wan3.0-video-prime (all-in-one: no payload = text-to-video)
            prompt: Video prompt
            duration: Duration in seconds, default 5, affects billing; wan2.5-preview supports only 5 / 10; wan3.0-video/prime 2-30 (pass -1 for smart duration)
            aspectRatio: Ratio / resolution mapping: 16:9 and 9:16 usually map to 1080P; 1:1 maps to 720P
            negativePrompt: Negative prompt
            promptExtend: Whether to extend the prompt, default true
            audioUrl: Optional audio URL when supported
            webhookUrl: Completion webhook URL
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "duration": duration, "aspectRatio": aspectRatio, "negativePrompt": negativePrompt, "promptExtend": promptExtend, "audioUrl": audioUrl, "webhookUrl": webhookUrl}, extra), request_options)

    async def run(self, *, model: str, prompt: str, duration: Optional[int] = None, aspectRatio: Optional[str] = None, negativePrompt: Optional[str] = None, promptExtend: Optional[bool] = None, audioUrl: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: wan2.7-t2v / wan2.5-t2v-preview / happyhorse-1.0-t2v / happyhorse-1.1-t2v / wan3.0-video / wan3.0-video-prime (all-in-one: no payload = text-to-video)
            prompt: Video prompt
            duration: Duration in seconds, default 5, affects billing; wan2.5-preview supports only 5 / 10; wan3.0-video/prime 2-30 (pass -1 for smart duration)
            aspectRatio: Ratio / resolution mapping: 16:9 and 9:16 usually map to 1080P; 1:1 maps to 720P
            negativePrompt: Negative prompt
            promptExtend: Whether to extend the prompt, default true
            audioUrl: Optional audio URL when supported
            webhookUrl: Completion webhook URL
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "duration": duration, "aspectRatio": aspectRatio, "negativePrompt": negativePrompt, "promptExtend": promptExtend, "audioUrl": audioUrl, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncQwenVideoVideoEdit(AsyncTaskCapability):
    """Qwen Video — Video Editing.

    ``POST /api/octoway/generator/qwen``
    """

    D = Descriptor(id="qwen-video/video-edit", mode="async", method="POST", path="/api/octoway/generator/qwen", query_path="/api/octoway/info/qwen?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: str, imageUrls: Optional[List[str]] = None, duration: Optional[int] = None, aspectRatio: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: wan2.7-videoedit / happyhorse-1.0-video-edit
            prompt: Edit instruction
            imageUrls: First item is the source video URL (required, 2-10s, mp4/mov, <=100MB); the rest are reference images for local replacement (jpg/png; wan2.7 <=4, happyhorse <=5)
            duration: Output duration in seconds; default = same as input, truncates only within [2,10]. Post-paid: final charge follows real usage, not this value
            aspectRatio: Ratio / resolution mapping
            webhookUrl: Completion webhook URL
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "duration": duration, "aspectRatio": aspectRatio, "webhookUrl": webhookUrl}, extra), request_options)

    async def run(self, *, model: str, prompt: str, imageUrls: Optional[List[str]] = None, duration: Optional[int] = None, aspectRatio: Optional[str] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: wan2.7-videoedit / happyhorse-1.0-video-edit
            prompt: Edit instruction
            imageUrls: First item is the source video URL (required, 2-10s, mp4/mov, <=100MB); the rest are reference images for local replacement (jpg/png; wan2.7 <=4, happyhorse <=5)
            duration: Output duration in seconds; default = same as input, truncates only within [2,10]. Post-paid: final charge follows real usage, not this value
            aspectRatio: Ratio / resolution mapping
            webhookUrl: Completion webhook URL
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "duration": duration, "aspectRatio": aspectRatio, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncQwenImageEdit(AsyncTaskCapability):
    """Qwen Image — Image Editing.

    ``POST /api/octoway/generator/qwen``
    """

    D = Descriptor(id="qwen/image-edit", mode="async", method="POST", path="/api/octoway/generator/qwen", query_path="/api/octoway/info/qwen?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: str, imageUrls: List[str], aspectRatio: Optional[str] = None, numImages: Optional[int] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: qwen-image-edit-plus / wan2.5-i2i-preview
            prompt: Edit instruction
            imageUrls: Image URL(s) to edit
            aspectRatio: Output ratio
            numImages: Number of images, default 1
            webhookUrl: Completion webhook URL
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "aspectRatio": aspectRatio, "numImages": numImages, "webhookUrl": webhookUrl}, extra), request_options)

    async def run(self, *, model: str, prompt: str, imageUrls: List[str], aspectRatio: Optional[str] = None, numImages: Optional[int] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: qwen-image-edit-plus / wan2.5-i2i-preview
            prompt: Edit instruction
            imageUrls: Image URL(s) to edit
            aspectRatio: Output ratio
            numImages: Number of images, default 1
            webhookUrl: Completion webhook URL
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "aspectRatio": aspectRatio, "numImages": numImages, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncQwenTextToImage(AsyncTaskCapability):
    """Qwen Image — Text to Image.

    ``POST /api/octoway/generator/qwen``
    """

    D = Descriptor(id="qwen/text-to-image", mode="async", method="POST", path="/api/octoway/generator/qwen", query_path="/api/octoway/info/qwen?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: str, aspectRatio: Optional[str] = None, numImages: Optional[int] = None, negativePrompt: Optional[str] = None, promptExtend: Optional[bool] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: qwen-image / qwen-image-plus / qwen-image-2.0 / qwen-image-2.0-pro / qwen-image-max / qwen-image-plus-2026-01-09 / wan2.7-image / wan2.7-image-pro / wan2.5-t2i-preview
            prompt: Image description
            aspectRatio: Output ratio: 1:1 / 16:9 / 9:16 / 4:3 / 3:4 / 2:3 / 3:2 / 21:9
            numImages: Number of images, default 1 (affects billing)
            negativePrompt: Negative prompt
            promptExtend: Whether to extend the prompt, default true
            webhookUrl: Completion webhook URL
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "aspectRatio": aspectRatio, "numImages": numImages, "negativePrompt": negativePrompt, "promptExtend": promptExtend, "webhookUrl": webhookUrl}, extra), request_options)

    async def run(self, *, model: str, prompt: str, aspectRatio: Optional[str] = None, numImages: Optional[int] = None, negativePrompt: Optional[str] = None, promptExtend: Optional[bool] = None, webhookUrl: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: qwen-image / qwen-image-plus / qwen-image-2.0 / qwen-image-2.0-pro / qwen-image-max / qwen-image-plus-2026-01-09 / wan2.7-image / wan2.7-image-pro / wan2.5-t2i-preview
            prompt: Image description
            aspectRatio: Output ratio: 1:1 / 16:9 / 9:16 / 4:3 / 3:4 / 2:3 / 3:2 / 21:9
            numImages: Number of images, default 1 (affects billing)
            negativePrompt: Negative prompt
            promptExtend: Whether to extend the prompt, default true
            webhookUrl: Completion webhook URL
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "aspectRatio": aspectRatio, "numImages": numImages, "negativePrompt": negativePrompt, "promptExtend": promptExtend, "webhookUrl": webhookUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSeedance2Frames(AsyncTaskCapability):
    """Seedance 2 — First/Last Frame Video.

    ``POST /api/octoway/generator/seedance2``
    """

    D = Descriptor(id="seedance2/frames", mode="async", method="POST", path="/api/octoway/generator/seedance2", query_path="/api/octoway/info/seedance2?id={id}", content_type="application/json")

    async def submit(self, *, model: Optional[str] = None, firstFrameUrl: str, lastFrameUrl: Optional[str] = None, prompt: Optional[str] = None, seconds: Optional[int] = None, resolution: Optional[str] = None, generateAudio: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Fixed seedance2
            firstFrameUrl: First-frame image URL (required)
            lastFrameUrl: Last-frame image URL (optional; produces a first-to-last transition)
            prompt: Transition / camera description (optional)
            seconds: Duration (sec) 4-15, default 5 (alias duration)
            resolution: Resolution 480p / 720p, default 720p
            generateAudio: Whether to generate audio, default false
        """
        return await self._submit(clean({"model": model, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "prompt": prompt, "seconds": seconds, "resolution": resolution, "generateAudio": generateAudio}, extra), request_options)

    async def run(self, *, model: Optional[str] = None, firstFrameUrl: str, lastFrameUrl: Optional[str] = None, prompt: Optional[str] = None, seconds: Optional[int] = None, resolution: Optional[str] = None, generateAudio: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Fixed seedance2
            firstFrameUrl: First-frame image URL (required)
            lastFrameUrl: Last-frame image URL (optional; produces a first-to-last transition)
            prompt: Transition / camera description (optional)
            seconds: Duration (sec) 4-15, default 5 (alias duration)
            resolution: Resolution 480p / 720p, default 720p
            generateAudio: Whether to generate audio, default false
        """
        return await self._run(
            clean({"model": model, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "prompt": prompt, "seconds": seconds, "resolution": resolution, "generateAudio": generateAudio}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSeedance2ImageToVideo(AsyncTaskCapability):
    """Seedance 2 — Image to Video.

    ``POST /api/octoway/generator/seedance2``
    """

    D = Descriptor(id="seedance2/image-to-video", mode="async", method="POST", path="/api/octoway/generator/seedance2", query_path="/api/octoway/info/seedance2?id={id}", content_type="application/json")

    async def submit(self, *, model: Optional[str] = None, prompt: Optional[str] = None, imageUrls: Optional[List[Any]] = None, seconds: Optional[int] = None, resolution: Optional[str] = None, generateAudio: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Fixed seedance2
            prompt: Video description (optional for image-to-video)
            imageUrls: Reference image URL array (<=2, must be publicly reachable)
            seconds: Duration (sec) 4-15, default 5
            resolution: Resolution 480p / 720p, default 720p
            generateAudio: Whether to generate audio, default false
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "seconds": seconds, "resolution": resolution, "generateAudio": generateAudio}, extra), request_options)

    async def run(self, *, model: Optional[str] = None, prompt: Optional[str] = None, imageUrls: Optional[List[Any]] = None, seconds: Optional[int] = None, resolution: Optional[str] = None, generateAudio: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Fixed seedance2
            prompt: Video description (optional for image-to-video)
            imageUrls: Reference image URL array (<=2, must be publicly reachable)
            seconds: Duration (sec) 4-15, default 5
            resolution: Resolution 480p / 720p, default 720p
            generateAudio: Whether to generate audio, default false
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "seconds": seconds, "resolution": resolution, "generateAudio": generateAudio}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSeedance2Seedance10(AsyncTaskCapability):
    """Seedance 2 — Seedance 1.0 (Text / Image).

    ``POST /api/octoway/generator/seedance2``
    """

    D = Descriptor(id="seedance2/seedance-1.0", mode="async", method="POST", path="/api/octoway/generator/seedance2", query_path="/api/octoway/info/seedance2?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: Optional[str] = None, seconds: Optional[int] = None, resolution: Optional[str] = None, ratio: Optional[str] = None, imageUrls: Optional[List[Any]] = None, firstFrameUrl: Optional[str] = None, lastFrameUrl: Optional[str] = None, seed: Optional[int] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: seedance-1.0-pro / seedance-1.0-pro-fast
            prompt: Video description (required for text-to-video, optional with images)
            seconds: Duration (sec) 3-10, default 5 (alias duration)
            resolution: 480P / 720P / 1080P / 2K / 4K, default 720P
            ratio: Aspect ratio, e.g. 16:9 / 9:16 / 1:1 (image mode follows the first frame)
            imageUrls: Image mode: ≤2 images used as first / last frame in order (or pass firstFrameUrl / lastFrameUrl)
            firstFrameUrl: First / last frame image URL (optional)
            lastFrameUrl: First / last frame image URL (optional)
            seed: Random seed (optional)
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "seconds": seconds, "resolution": resolution, "ratio": ratio, "imageUrls": imageUrls, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "seed": seed}, extra), request_options)

    async def run(self, *, model: str, prompt: Optional[str] = None, seconds: Optional[int] = None, resolution: Optional[str] = None, ratio: Optional[str] = None, imageUrls: Optional[List[Any]] = None, firstFrameUrl: Optional[str] = None, lastFrameUrl: Optional[str] = None, seed: Optional[int] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: seedance-1.0-pro / seedance-1.0-pro-fast
            prompt: Video description (required for text-to-video, optional with images)
            seconds: Duration (sec) 3-10, default 5 (alias duration)
            resolution: 480P / 720P / 1080P / 2K / 4K, default 720P
            ratio: Aspect ratio, e.g. 16:9 / 9:16 / 1:1 (image mode follows the first frame)
            imageUrls: Image mode: ≤2 images used as first / last frame in order (or pass firstFrameUrl / lastFrameUrl)
            firstFrameUrl: First / last frame image URL (optional)
            lastFrameUrl: First / last frame image URL (optional)
            seed: Random seed (optional)
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "seconds": seconds, "resolution": resolution, "ratio": ratio, "imageUrls": imageUrls, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "seed": seed}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSeedance2TextToVideo(AsyncTaskCapability):
    """Seedance 2 — Text to Video.

    ``POST /api/octoway/generator/seedance2``
    """

    D = Descriptor(id="seedance2/text-to-video", mode="async", method="POST", path="/api/octoway/generator/seedance2", query_path="/api/octoway/info/seedance2?id={id}", content_type="application/json")

    async def submit(self, *, model: Optional[str] = None, prompt: str, seconds: Optional[int] = None, resolution: Optional[str] = None, ratio: Optional[str] = None, size: Optional[str] = None, generateAudio: Optional[bool] = None, seed: Optional[int] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Fixed seedance2 (default)
            prompt: Video description
            seconds: Duration (sec) 4-15, default 5 (alias duration)
            resolution: Resolution 480p / 720p, default 720p (1080p downgrades to 720p)
            ratio: Ratio auto / 21:9 / 16:9 / 4:3 / 1:1 / 3:4 / 9:16 (or use size)
            size: Pixel size e.g. 1280x720 (or use ratio)
            generateAudio: Whether to generate audio, default false
            seed: Random seed (optional)
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "seconds": seconds, "resolution": resolution, "ratio": ratio, "size": size, "generateAudio": generateAudio, "seed": seed}, extra), request_options)

    async def run(self, *, model: Optional[str] = None, prompt: str, seconds: Optional[int] = None, resolution: Optional[str] = None, ratio: Optional[str] = None, size: Optional[str] = None, generateAudio: Optional[bool] = None, seed: Optional[int] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Fixed seedance2 (default)
            prompt: Video description
            seconds: Duration (sec) 4-15, default 5 (alias duration)
            resolution: Resolution 480p / 720p, default 720p (1080p downgrades to 720p)
            ratio: Ratio auto / 21:9 / 16:9 / 4:3 / 1:1 / 3:4 / 9:16 (or use size)
            size: Pixel size e.g. 1280x720 (or use ratio)
            generateAudio: Whether to generate audio, default false
            seed: Random seed (optional)
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "seconds": seconds, "resolution": resolution, "ratio": ratio, "size": size, "generateAudio": generateAudio, "seed": seed}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSeedreamImageToImage(AsyncTaskCapability):
    """Seedream — Reference to Image.

    ``POST /api/octoway/generator/seedream``
    """

    D = Descriptor(id="seedream/image-to-image", mode="async", method="POST", path="/api/octoway/generator/seedream", query_path="/api/octoway/info/seedream?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: Optional[str] = None, imageUrls: List[Any], resolution: Optional[str] = None, aspectRatio: Optional[str] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: seedream-5.0-pro / seedream-5.0-lite / seedream-4.5 / seedream-4.0
            prompt: Image description (optional)
            imageUrls: Reference image URL array (publicly reachable); limit per the table
            resolution: 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by seedream-5.0-pro / seedream-5.0-lite / seedream-4.5 / seedream-4.0 (others use the default output and reject it)
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "resolution": resolution, "aspectRatio": aspectRatio, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options)

    async def run(self, *, model: str, prompt: Optional[str] = None, imageUrls: List[Any], resolution: Optional[str] = None, aspectRatio: Optional[str] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: seedream-5.0-pro / seedream-5.0-lite / seedream-4.5 / seedream-4.0
            prompt: Image description (optional)
            imageUrls: Reference image URL array (publicly reachable); limit per the table
            resolution: 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by seedream-5.0-pro / seedream-5.0-lite / seedream-4.5 / seedream-4.0 (others use the default output and reject it)
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "resolution": resolution, "aspectRatio": aspectRatio, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSeedreamTextToImage(AsyncTaskCapability):
    """Seedream — Text to Image.

    ``POST /api/octoway/generator/seedream``
    """

    D = Descriptor(id="seedream/text-to-image", mode="async", method="POST", path="/api/octoway/generator/seedream", query_path="/api/octoway/info/seedream?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: str, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: seedream-5.0-pro / seedream-5.0-lite / seedream-4.5 / seedream-4.0
            prompt: Image description
            resolution: 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by seedream-5.0-pro / seedream-5.0-lite / seedream-4.5 / seedream-4.0 (others use the default output and reject it)
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "resolution": resolution, "aspectRatio": aspectRatio, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options)

    async def run(self, *, model: str, prompt: str, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: seedream-5.0-pro / seedream-5.0-lite / seedream-4.5 / seedream-4.0
            prompt: Image description
            resolution: 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by seedream-5.0-pro / seedream-5.0-lite / seedream-4.5 / seedream-4.0 (others use the default output and reject it)
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "resolution": resolution, "aspectRatio": aspectRatio, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSoraImageToImage(AsyncTaskCapability):
    """GPT-Image — Image to Image.

    ``POST /api/octoway/generator/gpt-image``
    """

    D = Descriptor(id="sora/image-to-image", mode="async", method="POST", path="/api/octoway/generator/gpt-image", query_path="/api/octoway/info/gpt-image?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: str, filesUrl: List[str], size: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: gpt-image-1 / gpt-image-1.5 / gpt-image-2 / gpt-image-2.5-flare / gpt-image-2.5-sunburst
            prompt: Image description (1–4000 chars)
            filesUrl: Reference image URL(s)
            size: Prefer official pixel sizes (default 1024x1024). Square 1024x1024 / 2048x2048(2K); landscape 1536x1024 / 1792x1024 / 1920x1080 / 2048x1152(2K) / 3840x2160(4K); portrait 1024x1536 / 1024x1792 / 1080x1920 / 2160x3840(4K). Ratio aliases 1:1 / 2:3 / 3:2 / 16:9 / 9:16 are legacy-only (not recommended); invalid/missing falls back to 1024x1024
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "filesUrl": filesUrl, "size": size}, extra), request_options)

    async def run(self, *, model: str, prompt: str, filesUrl: List[str], size: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: gpt-image-1 / gpt-image-1.5 / gpt-image-2 / gpt-image-2.5-flare / gpt-image-2.5-sunburst
            prompt: Image description (1–4000 chars)
            filesUrl: Reference image URL(s)
            size: Prefer official pixel sizes (default 1024x1024). Square 1024x1024 / 2048x2048(2K); landscape 1536x1024 / 1792x1024 / 1920x1080 / 2048x1152(2K) / 3840x2160(4K); portrait 1024x1536 / 1024x1792 / 1080x1920 / 2160x3840(4K). Ratio aliases 1:1 / 2:3 / 3:2 / 16:9 / 9:16 are legacy-only (not recommended); invalid/missing falls back to 1024x1024
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "filesUrl": filesUrl, "size": size}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSoraSyncCall(AsyncDirectCapability):
    """GPT-Image — Synchronous call (GPT-Image).

    ``POST /v1/images/generations``
    """

    D = Descriptor(id="sora/sync-call", mode="sync", method="POST", path="/v1/images/generations", content_type="application/json")

    async def run(self, *, model: str, prompt: str, size: Optional[str] = None, response_format: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Any:
        """Send the request and return the result directly (no polling).

        Args:
            model: gpt-image-1 / gpt-image-1.5 / gpt-image-2 / gpt-image-2.5-flare / gpt-image-2.5-sunburst
            prompt: Image description
            size: Output size (official pixels, default 1024x1024)
            response_format: url (a stable, long-lived link on our CDN — it does not expire shortly after generation) or b64_json (inline image data; gpt-image-1 often returns this)
        """
        return await self._run(clean({"model": model, "prompt": prompt, "size": size, "response_format": response_format}, extra), request_options)


class AsyncSoraSyncCallEdits(AsyncDirectCapability):
    """GPT-Image — Image-to-image (edits).

    ``POST /v1/images/edits``
    """

    D = Descriptor(id="sora/sync-call#edits", mode="sync", method="POST", path="/v1/images/edits", content_type="multipart/form-data", form_names={"image":"image[]"}, file_fields=("image", "mask",))

    async def run(self, *, model: str, image: List[Uploadable], prompt: str, mask: Optional[Uploadable] = None, size: Optional[str] = None, response_format: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Any:
        """Send the request and return the result directly (no polling).

        Args:
            model: gpt-image-1 / gpt-image-1.5 / gpt-image-2 / gpt-image-2.5-flare / gpt-image-2.5-sunburst
            image: Reference image file(s) (repeat the image[] field for multiple). png / jpg / webp
            prompt: Edit / redraw description
            mask: Optional. Inpainting mask (transparent area = region to redraw); must match the reference image size
            size: Output size (official pixels, default 1024x1024)
            response_format: url (our CDN link) or b64_json (inline image data)
        """
        return await self._run(clean({"model": model, "image": image, "prompt": prompt, "mask": mask, "size": size, "response_format": response_format}, extra), request_options)


class AsyncSoraSyncCallVariations(AsyncDirectCapability):
    """GPT-Image — Image variations.

    ``POST /v1/images/variations``
    """

    D = Descriptor(id="sora/sync-call#variations", mode="sync", method="POST", path="/v1/images/variations", content_type="multipart/form-data", form_names={"image":"image[]"}, file_fields=("image",))

    async def run(self, *, model: str, image: List[Uploadable], size: Optional[str] = None, response_format: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Any:
        """Send the request and return the result directly (no polling).

        Args:
            model: gpt-image-1 / gpt-image-1.5 / gpt-image-2 / gpt-image-2.5-flare / gpt-image-2.5-sunburst
            image: Reference image file (single). png / jpg / webp
            size: Output size (official pixels, default 1024x1024)
            response_format: url (our CDN link) or b64_json (inline image data)
        """
        return await self._run(clean({"model": model, "image": image, "size": size, "response_format": response_format}, extra), request_options)


class AsyncSoraTextToImage(AsyncTaskCapability):
    """GPT-Image — Text to Image.

    ``POST /api/octoway/generator/gpt-image``
    """

    D = Descriptor(id="sora/text-to-image", mode="async", method="POST", path="/api/octoway/generator/gpt-image", query_path="/api/octoway/info/gpt-image?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: str, size: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: gpt-image-1 / gpt-image-1.5 / gpt-image-2 / gpt-image-2.5-flare / gpt-image-2.5-sunburst
            prompt: Image description (1–4000 chars)
            size: Prefer official pixel sizes (default 1024x1024). Square 1024x1024 / 2048x2048(2K); landscape 1536x1024 / 1792x1024 / 1920x1080 / 2048x1152(2K) / 3840x2160(4K); portrait 1024x1536 / 1024x1792 / 1080x1920 / 2160x3840(4K). Ratio aliases 1:1 / 2:3 / 3:2 / 16:9 / 9:16 are legacy-only (not recommended); invalid/missing falls back to 1024x1024
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "size": size}, extra), request_options)

    async def run(self, *, model: str, prompt: str, size: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: gpt-image-1 / gpt-image-1.5 / gpt-image-2 / gpt-image-2.5-flare / gpt-image-2.5-sunburst
            prompt: Image description (1–4000 chars)
            size: Prefer official pixel sizes (default 1024x1024). Square 1024x1024 / 2048x2048(2K); landscape 1536x1024 / 1792x1024 / 1920x1080 / 2048x1152(2K) / 3840x2160(4K); portrait 1024x1536 / 1024x1792 / 1080x1920 / 2160x3840(4K). Ratio aliases 1:1 / 2:3 / 3:2 / 16:9 / 9:16 are legacy-only (not recommended); invalid/missing falls back to 1024x1024
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "size": size}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSora2ImageToVideo(AsyncTaskCapability):
    """Sora 2 — Image to Video.

    ``POST /api/octoway/generator/sora2``
    """

    D = Descriptor(id="sora2/image-to-video", mode="async", method="POST", path="/api/octoway/generator/sora2", query_path="/api/octoway/info/sora2?id={id}", content_type="application/json")

    async def submit(self, *, model: Optional[str] = None, prompt: str, url: str, aspectRatio: Optional[str] = None, duration: Optional[int] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Fixed sora-2
            prompt: Video description
            url: Input image URL
            aspectRatio: Ratio 16:9 / 9:16
            duration: Duration (sec) 4 / 8 / 12
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "url": url, "aspectRatio": aspectRatio, "duration": duration}, extra), request_options)

    async def run(self, *, model: Optional[str] = None, prompt: str, url: str, aspectRatio: Optional[str] = None, duration: Optional[int] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Fixed sora-2
            prompt: Video description
            url: Input image URL
            aspectRatio: Ratio 16:9 / 9:16
            duration: Duration (sec) 4 / 8 / 12
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "url": url, "aspectRatio": aspectRatio, "duration": duration}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSora2TextToVideo(AsyncTaskCapability):
    """Sora 2 — Text to Video.

    ``POST /api/octoway/generator/sora2``
    """

    D = Descriptor(id="sora2/text-to-video", mode="async", method="POST", path="/api/octoway/generator/sora2", query_path="/api/octoway/info/sora2?id={id}", content_type="application/json")

    async def submit(self, *, model: Optional[str] = None, prompt: str, aspectRatio: Optional[str] = None, duration: Optional[int] = None, size: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Fixed sora-2
            prompt: Video description
            aspectRatio: Ratio 16:9 / 9:16, default 9:16
            duration: Duration (sec) 4 / 8 / 12, default 8
            size: small / large (no billing impact)
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "aspectRatio": aspectRatio, "duration": duration, "size": size}, extra), request_options)

    async def run(self, *, model: Optional[str] = None, prompt: str, aspectRatio: Optional[str] = None, duration: Optional[int] = None, size: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Fixed sora-2
            prompt: Video description
            aspectRatio: Ratio 16:9 / 9:16, default 9:16
            duration: Duration (sec) 4 / 8 / 12, default 8
            size: small / large (no billing impact)
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "aspectRatio": aspectRatio, "duration": duration, "size": size}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSunoAddInstrumental(AsyncTaskCapability):
    """Suno — Add Instrumental.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/add-instrumental", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="add_instrumental")

    async def submit(self, *, model: str, clipId: str, rangeStartS: float, rangeEndS: float, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Model version (v6 recommended)
            clipId: Source clip ID
            rangeStartS: Start second of the section
            rangeEndS: End second of the section
        """
        return await self._submit(clean({"model": model, "clipId": clipId, "rangeStartS": rangeStartS, "rangeEndS": rangeEndS}, extra), request_options)

    async def run(self, *, model: str, clipId: str, rangeStartS: float, rangeEndS: float, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Model version (v6 recommended)
            clipId: Source clip ID
            rangeStartS: Start second of the section
            rangeEndS: End second of the section
        """
        return await self._run(
            clean({"model": model, "clipId": clipId, "rangeStartS": rangeStartS, "rangeEndS": rangeEndS}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSunoAddVocals(AsyncTaskCapability):
    """Suno — Add Vocals.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/add-vocals", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="add_vocals")

    async def submit(self, *, model: str, clipId: str, rangeStartS: float, rangeEndS: float, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Model version (v6 recommended)
            clipId: Source clip ID
            rangeStartS: Start second of the section
            rangeEndS: End second of the section
        """
        return await self._submit(clean({"model": model, "clipId": clipId, "rangeStartS": rangeStartS, "rangeEndS": rangeEndS}, extra), request_options)

    async def run(self, *, model: str, clipId: str, rangeStartS: float, rangeEndS: float, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Model version (v6 recommended)
            clipId: Source clip ID
            rangeStartS: Start second of the section
            rangeEndS: End second of the section
        """
        return await self._run(
            clean({"model": model, "clipId": clipId, "rangeStartS": rangeStartS, "rangeEndS": rangeEndS}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSunoAdjustSpeed(AsyncTaskCapability):
    """Suno — Adjust Speed.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/adjust-speed", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="adjustSpeed")

    async def submit(self, *, clipId: str, speedMultiplier: float, keepPitch: Optional[bool] = None, title: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            clipId: Source clip ID
            speedMultiplier: Speed multiplier, 0.25-4.0 (1.0 = original)
            keepPitch: Keep original pitch (true recommended)
            title: New title (optional)
        """
        return await self._submit(clean({"clipId": clipId, "speedMultiplier": speedMultiplier, "keepPitch": keepPitch, "title": title}, extra), request_options)

    async def run(self, *, clipId: str, speedMultiplier: float, keepPitch: Optional[bool] = None, title: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            clipId: Source clip ID
            speedMultiplier: Speed multiplier, 0.25-4.0 (1.0 = original)
            keepPitch: Keep original pitch (true recommended)
            title: New title (optional)
        """
        return await self._run(
            clean({"clipId": clipId, "speedMultiplier": speedMultiplier, "keepPitch": keepPitch, "title": title}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSunoAudioCrop(AsyncTaskCapability):
    """Suno — Crop.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/audio-crop", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="audioCrop")

    async def submit(self, *, clipId: str, cropStartS: float, cropEndS: float, isCropRemove: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            clipId: Source clip ID
            cropStartS: Crop start second
            cropEndS: Crop end second
            isCropRemove: false = keep selection (default) / true = remove selection
        """
        return await self._submit(clean({"clipId": clipId, "cropStartS": cropStartS, "cropEndS": cropEndS, "isCropRemove": isCropRemove}, extra), request_options)

    async def run(self, *, clipId: str, cropStartS: float, cropEndS: float, isCropRemove: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            clipId: Source clip ID
            cropStartS: Crop start second
            cropEndS: Crop end second
            isCropRemove: false = keep selection (default) / true = remove selection
        """
        return await self._run(
            clean({"clipId": clipId, "cropStartS": cropStartS, "cropEndS": cropEndS, "isCropRemove": isCropRemove}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSunoAudioFade(AsyncTaskCapability):
    """Suno — Fade In / Out.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/audio-fade", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="audioFade")

    async def submit(self, *, clipId: str, fadeInTime: Optional[float] = None, fadeOutTime: Optional[float] = None, title: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            clipId: Source clip ID
            fadeInTime: Fade-in end time (seconds); either this or fadeOutTime
            fadeOutTime: Fade-out start time (seconds); either this or fadeInTime
            title: Title after the op (optional)
        """
        return await self._submit(clean({"clipId": clipId, "fadeInTime": fadeInTime, "fadeOutTime": fadeOutTime, "title": title}, extra), request_options)

    async def run(self, *, clipId: str, fadeInTime: Optional[float] = None, fadeOutTime: Optional[float] = None, title: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            clipId: Source clip ID
            fadeInTime: Fade-in end time (seconds); either this or fadeOutTime
            fadeOutTime: Fade-out start time (seconds); either this or fadeInTime
            title: Title after the op (optional)
        """
        return await self._run(
            clean({"clipId": clipId, "fadeInTime": fadeInTime, "fadeOutTime": fadeOutTime, "title": title}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSunoCover(AsyncTaskCapability):
    """Suno — Cover.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/cover", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="cover")

    async def submit(self, *, model: str, clipId: str, customMode: Optional[bool] = None, prompt: Optional[str] = None, tags: Optional[str] = None, title: Optional[str] = None, vocalGender: Optional[Literal["m", "f"]] = None, makeInstrumental: Optional[bool] = None, styleWeight: Optional[float] = None, audioWeight: Optional[float] = None, weirdnessConstraint: Optional[float] = None, personaId: Optional[str] = None, artistClipId: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Model version (v6 recommended)
            clipId: ID of the clip to cover
            customMode: Custom mode: when true, prompt is exact lyrics; when false, a style description
            prompt: Style / rework description, e.g. "make it a female reggae voice"
            tags: Target style tags, e.g. Hip-Hop/Rap, Happy
            title: Song title
            vocalGender: Vocal gender: m (male) / f (female)
            makeInstrumental: Instrumental only (no vocals), default false
            styleWeight: Style weight; higher sticks closer to tags
            audioWeight: Original-audio influence weight (for audio-based tasks)
            weirdnessConstraint: Creativity / weirdness; higher is bolder
            personaId: Voice persona ID (sing with a persona)
            artistClipId: Reference clip ID for style
        """
        return await self._submit(clean({"model": model, "clipId": clipId, "customMode": customMode, "prompt": prompt, "tags": tags, "title": title, "vocalGender": vocalGender, "makeInstrumental": makeInstrumental, "styleWeight": styleWeight, "audioWeight": audioWeight, "weirdnessConstraint": weirdnessConstraint, "personaId": personaId, "artistClipId": artistClipId}, extra), request_options)

    async def run(self, *, model: str, clipId: str, customMode: Optional[bool] = None, prompt: Optional[str] = None, tags: Optional[str] = None, title: Optional[str] = None, vocalGender: Optional[Literal["m", "f"]] = None, makeInstrumental: Optional[bool] = None, styleWeight: Optional[float] = None, audioWeight: Optional[float] = None, weirdnessConstraint: Optional[float] = None, personaId: Optional[str] = None, artistClipId: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Model version (v6 recommended)
            clipId: ID of the clip to cover
            customMode: Custom mode: when true, prompt is exact lyrics; when false, a style description
            prompt: Style / rework description, e.g. "make it a female reggae voice"
            tags: Target style tags, e.g. Hip-Hop/Rap, Happy
            title: Song title
            vocalGender: Vocal gender: m (male) / f (female)
            makeInstrumental: Instrumental only (no vocals), default false
            styleWeight: Style weight; higher sticks closer to tags
            audioWeight: Original-audio influence weight (for audio-based tasks)
            weirdnessConstraint: Creativity / weirdness; higher is bolder
            personaId: Voice persona ID (sing with a persona)
            artistClipId: Reference clip ID for style
        """
        return await self._run(
            clean({"model": model, "clipId": clipId, "customMode": customMode, "prompt": prompt, "tags": tags, "title": title, "vocalGender": vocalGender, "makeInstrumental": makeInstrumental, "styleWeight": styleWeight, "audioWeight": audioWeight, "weirdnessConstraint": weirdnessConstraint, "personaId": personaId, "artistClipId": artistClipId}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSunoCreate(AsyncTaskCapability):
    """Suno — Create New Music.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/create", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="create")

    async def submit(self, *, model: str, prompt: Optional[str] = None, tags: Optional[str] = None, title: Optional[str] = None, customMode: Optional[bool] = None, negativeTags: Optional[Union[str, List[Any]]] = None, vocalGender: Optional[Literal["m", "f"]] = None, makeInstrumental: Optional[bool] = None, styleWeight: Optional[float] = None, audioWeight: Optional[float] = None, weirdnessConstraint: Optional[float] = None, personaId: Optional[str] = None, artistClipId: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Model version: v6 (v6 Pro — strongest and most balanced, recommended default) / v6-mini (lighter, less resource-hungry) / v6-wild (better for experimental, wilder styles). Legacy v55 / v50 / v45+ / v45 / v45-lite / v40 are still accepted but always run as v6 Pro; to use mini / wild you must pass v6-mini / v6-wild explicitly.
            prompt: Style description, or exact lyrics in custom mode
            tags: Style tags, e.g. Pop, Upbeat
            title: Song title
            customMode: Custom mode: when true, prompt is exact lyrics; when false, a style description
            negativeTags: Style tags to exclude
            vocalGender: Vocal gender: m (male) / f (female)
            makeInstrumental: Instrumental only (no vocals), default false
            styleWeight: Style weight; higher sticks closer to tags
            audioWeight: Original-audio influence weight (for audio-based tasks)
            weirdnessConstraint: Creativity / weirdness; higher is bolder
            personaId: Voice persona ID (sing with a persona)
            artistClipId: Reference clip ID for style
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "tags": tags, "title": title, "customMode": customMode, "negativeTags": negativeTags, "vocalGender": vocalGender, "makeInstrumental": makeInstrumental, "styleWeight": styleWeight, "audioWeight": audioWeight, "weirdnessConstraint": weirdnessConstraint, "personaId": personaId, "artistClipId": artistClipId}, extra), request_options)

    async def run(self, *, model: str, prompt: Optional[str] = None, tags: Optional[str] = None, title: Optional[str] = None, customMode: Optional[bool] = None, negativeTags: Optional[Union[str, List[Any]]] = None, vocalGender: Optional[Literal["m", "f"]] = None, makeInstrumental: Optional[bool] = None, styleWeight: Optional[float] = None, audioWeight: Optional[float] = None, weirdnessConstraint: Optional[float] = None, personaId: Optional[str] = None, artistClipId: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Model version: v6 (v6 Pro — strongest and most balanced, recommended default) / v6-mini (lighter, less resource-hungry) / v6-wild (better for experimental, wilder styles). Legacy v55 / v50 / v45+ / v45 / v45-lite / v40 are still accepted but always run as v6 Pro; to use mini / wild you must pass v6-mini / v6-wild explicitly.
            prompt: Style description, or exact lyrics in custom mode
            tags: Style tags, e.g. Pop, Upbeat
            title: Song title
            customMode: Custom mode: when true, prompt is exact lyrics; when false, a style description
            negativeTags: Style tags to exclude
            vocalGender: Vocal gender: m (male) / f (female)
            makeInstrumental: Instrumental only (no vocals), default false
            styleWeight: Style weight; higher sticks closer to tags
            audioWeight: Original-audio influence weight (for audio-based tasks)
            weirdnessConstraint: Creativity / weirdness; higher is bolder
            personaId: Voice persona ID (sing with a persona)
            artistClipId: Reference clip ID for style
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "tags": tags, "title": title, "customMode": customMode, "negativeTags": negativeTags, "vocalGender": vocalGender, "makeInstrumental": makeInstrumental, "styleWeight": styleWeight, "audioWeight": audioWeight, "weirdnessConstraint": weirdnessConstraint, "personaId": personaId, "artistClipId": artistClipId}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSunoCustomModel(AsyncTaskCapability):
    """Suno — Custom Model.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/custom-model", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="customModel")

    async def submit(self, *, audioUrl: List[str], name: str, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            audioUrl: Array of training audio URLs (>=6 downloadable links)
            name: Custom model name
        """
        return await self._submit(clean({"audioUrl": audioUrl, "name": name}, extra), request_options)

    async def run(self, *, audioUrl: List[str], name: str, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            audioUrl: Array of training audio URLs (>=6 downloadable links)
            name: Custom model name
        """
        return await self._run(
            clean({"audioUrl": audioUrl, "name": name}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSunoDownload(AsyncDirectCapability):
    """Suno — Song Download.

    ``POST /api/octoway/v2/suno/download``
    """

    D = Descriptor(id="suno/download", mode="sync", method="POST", path="/api/octoway/v2/suno/download", content_type="application/json", task="download")

    async def run(self, *, clipId: Optional[str] = None, url: Optional[str] = None, taskId: Optional[str] = None, clipIndex: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Any:
        """Send the request and return the result directly (no polling).

        Args:
            clipId: Song clip ID. Exactly one of clipId / url / taskId is required (if several are sent, priority is clipId > url > taskId)
            url: Suno song page URL, e.g. https://suno.com/song/<clipId>; the ID is extracted automatically (one of the three)
            taskId: One of your suno task IDs (the one returned on submit and used with GET /api/octoway/info/suno?id=); the clip ID is resolved from that task automatically (one of the three). If the task result is queryable, it is downloadable — ownership is not checked here either. For export tasks (mp4 / wav / timeline / downbeats) that have no clip list, the clip ID submitted with the task is used
            clipIndex: Used with taskId: a generation task usually yields 2 songs — pick which one (0-based, default 0). One call downloads one song; if out of range, the error tells you how many songs the task actually has
        """
        return await self._run(clean({"clipId": clipId, "url": url, "taskId": taskId, "clipIndex": clipIndex}, extra), request_options)


class AsyncSunoExport(AsyncTaskCapability):
    """Suno — Export MP4 / WAV / Timeline / Downbeats.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/export", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="mp4")

    async def submit(self, *, clipId: str, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            clipId: Source clip ID
        """
        return await self._submit(clean({"clipId": clipId}, extra), request_options)

    async def run(self, *, clipId: str, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            clipId: Source clip ID
        """
        return await self._run(
            clean({"clipId": clipId}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSunoExtend(AsyncTaskCapability):
    """Suno — Extend Song.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/extend", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="extend")

    async def submit(self, *, model: str, clipId: str, continueAt: Optional[float] = None, styleWeight: Optional[float] = None, audioWeight: Optional[float] = None, weirdnessConstraint: Optional[float] = None, personaId: Optional[str] = None, artistClipId: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Model version (v6 recommended)
            clipId: ID of the clip to extend
            continueAt: Second to continue from
            styleWeight: Style weight; higher sticks closer to tags
            audioWeight: Original-audio influence weight (for audio-based tasks)
            weirdnessConstraint: Creativity / weirdness; higher is bolder
            personaId: Voice persona ID (sing with a persona)
            artistClipId: Reference clip ID for style
        """
        return await self._submit(clean({"model": model, "clipId": clipId, "continueAt": continueAt, "styleWeight": styleWeight, "audioWeight": audioWeight, "weirdnessConstraint": weirdnessConstraint, "personaId": personaId, "artistClipId": artistClipId}, extra), request_options)

    async def run(self, *, model: str, clipId: str, continueAt: Optional[float] = None, styleWeight: Optional[float] = None, audioWeight: Optional[float] = None, weirdnessConstraint: Optional[float] = None, personaId: Optional[str] = None, artistClipId: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Model version (v6 recommended)
            clipId: ID of the clip to extend
            continueAt: Second to continue from
            styleWeight: Style weight; higher sticks closer to tags
            audioWeight: Original-audio influence weight (for audio-based tasks)
            weirdnessConstraint: Creativity / weirdness; higher is bolder
            personaId: Voice persona ID (sing with a persona)
            artistClipId: Reference clip ID for style
        """
        return await self._run(
            clean({"model": model, "clipId": clipId, "continueAt": continueAt, "styleWeight": styleWeight, "audioWeight": audioWeight, "weirdnessConstraint": weirdnessConstraint, "personaId": personaId, "artistClipId": artistClipId}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSunoGenStemAll(AsyncTaskCapability):
    """Suno — Get Instrument Stems (MIDI).

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/gen-stem-all", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="gen_stem_all")

    async def submit(self, *, clipId: str, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            clipId: ID of the song clip to split
        """
        return await self._submit(clean({"clipId": clipId}, extra), request_options)

    async def run(self, *, clipId: str, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            clipId: ID of the song clip to split
        """
        return await self._run(
            clean({"clipId": clipId}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSunoGenStemTwo(AsyncTaskCapability):
    """Suno — Vocal + Instrumental Split.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/gen-stem-two", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="gen_stem_two")

    async def submit(self, *, clipId: str, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            clipId: ID of the song clip to split
        """
        return await self._submit(clean({"clipId": clipId}, extra), request_options)

    async def run(self, *, clipId: str, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            clipId: ID of the song clip to split
        """
        return await self._run(
            clean({"clipId": clipId}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSunoImageGenerate(AsyncTaskCapability):
    """Suno — Cover Image.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/image-generate", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="imageGenerate")

    async def submit(self, *, prompt: str, imageGenCategory: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            prompt: Cover image description
            imageGenCategory: basic (default, 2) / advanced (80)
        """
        return await self._submit(clean({"prompt": prompt, "imageGenCategory": imageGenCategory}, extra), request_options)

    async def run(self, *, prompt: str, imageGenCategory: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            prompt: Cover image description
            imageGenCategory: basic (default, 2) / advanced (80)
        """
        return await self._run(
            clean({"prompt": prompt, "imageGenCategory": imageGenCategory}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSunoInspiration(AsyncTaskCapability):
    """Suno — Generate from Inspiration.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/inspiration", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="inspiration")

    async def submit(self, *, model: str, playlistId: str, prompt: Optional[str] = None, personaId: Optional[str] = None, styleWeight: Optional[float] = None, audioWeight: Optional[float] = None, weirdnessConstraint: Optional[float] = None, artistClipId: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Model version (v6 recommended)
            playlistId: Inspiration playlist ID (from playlist_create)
            prompt: Optional extra style description
            personaId: Vox Persona mode (optional): with artistClipId + personaStyle="vox" to sing with a voice persona
            styleWeight: Style weight; higher sticks closer to tags
            audioWeight: Original-audio influence weight (for audio-based tasks)
            weirdnessConstraint: Creativity / weirdness; higher is bolder
            artistClipId: Reference clip ID for style
        """
        return await self._submit(clean({"model": model, "playlistId": playlistId, "prompt": prompt, "personaId": personaId, "styleWeight": styleWeight, "audioWeight": audioWeight, "weirdnessConstraint": weirdnessConstraint, "artistClipId": artistClipId}, extra), request_options)

    async def run(self, *, model: str, playlistId: str, prompt: Optional[str] = None, personaId: Optional[str] = None, styleWeight: Optional[float] = None, audioWeight: Optional[float] = None, weirdnessConstraint: Optional[float] = None, artistClipId: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Model version (v6 recommended)
            playlistId: Inspiration playlist ID (from playlist_create)
            prompt: Optional extra style description
            personaId: Vox Persona mode (optional): with artistClipId + personaStyle="vox" to sing with a voice persona
            styleWeight: Style weight; higher sticks closer to tags
            audioWeight: Original-audio influence weight (for audio-based tasks)
            weirdnessConstraint: Creativity / weirdness; higher is bolder
            artistClipId: Reference clip ID for style
        """
        return await self._run(
            clean({"model": model, "playlistId": playlistId, "prompt": prompt, "personaId": personaId, "styleWeight": styleWeight, "audioWeight": audioWeight, "weirdnessConstraint": weirdnessConstraint, "artistClipId": artistClipId}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSunoLyrics(AsyncTaskCapability):
    """Suno — Generate Lyrics.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/lyrics", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="lyrics")

    async def submit(self, *, prompt: str, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            prompt: Lyric theme description
        """
        return await self._submit(clean({"prompt": prompt}, extra), request_options)

    async def run(self, *, prompt: str, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            prompt: Lyric theme description
        """
        return await self._run(
            clean({"prompt": prompt}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSunoMashup(AsyncTaskCapability):
    """Suno — Mashup Two Songs.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/mashup", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="mashup")

    async def submit(self, *, model: str, mashupClipIds: List[Any], request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Model version (v6 recommended)
            mashupClipIds: The two clip IDs to mash up (exactly 2)
        """
        return await self._submit(clean({"model": model, "mashupClipIds": mashupClipIds}, extra), request_options)

    async def run(self, *, model: str, mashupClipIds: List[Any], request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Model version (v6 recommended)
            mashupClipIds: The two clip IDs to mash up (exactly 2)
        """
        return await self._run(
            clean({"model": model, "mashupClipIds": mashupClipIds}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSunoMashupLyrics(AsyncTaskCapability):
    """Suno — Merge Two Lyrics.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/mashup-lyrics", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="mashupLyrics")

    async def submit(self, *, lyricsA: str, lyricsB: str, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            lyricsA: First lyrics text
            lyricsB: Second lyrics text
        """
        return await self._submit(clean({"lyricsA": lyricsA, "lyricsB": lyricsB}, extra), request_options)

    async def run(self, *, lyricsA: str, lyricsB: str, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            lyricsA: First lyrics text
            lyricsB: Second lyrics text
        """
        return await self._run(
            clean({"lyricsA": lyricsA, "lyricsB": lyricsB}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSunoMidi(AsyncTaskCapability):
    """Suno — MIDI Download.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/midi", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="mdi")

    async def submit(self, *, clipId: str, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            clipId: Must be a clipId returned by gen_stem_all on your own account
        """
        return await self._submit(clean({"clipId": clipId}, extra), request_options)

    async def run(self, *, clipId: str, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            clipId: Must be a clipId returned by gen_stem_all on your own account
        """
        return await self._run(
            clean({"clipId": clipId}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSunoPersona(AsyncTaskCapability):
    """Suno — Voice Persona.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/persona", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="persona")

    async def submit(self, *, clipId: str, name: str, description: Optional[str] = None, is_public: Optional[bool] = None, persona_type: Optional[str] = None, vox_audio_id: Optional[str] = None, vocal_start_s: Optional[float] = None, vocal_end_s: Optional[float] = None, user_input_styles: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            clipId: Source clip ID providing the voice
            name: Persona name
            description: Persona description, e.g. "soulful R&B voice"
            is_public: Whether the persona is public, default false
            persona_type: Persona type, e.g. vox (voice)
            vox_audio_id: Vox audio ID (source for extracting the voice)
            vocal_start_s: Vocal segment start (seconds)
            vocal_end_s: Vocal segment end (seconds)
            user_input_styles: Style description, e.g. "soulful vocals, R&B, smooth harmonies"
        """
        return await self._submit(clean({"clipId": clipId, "name": name, "description": description, "is_public": is_public, "persona_type": persona_type, "vox_audio_id": vox_audio_id, "vocal_start_s": vocal_start_s, "vocal_end_s": vocal_end_s, "user_input_styles": user_input_styles}, extra), request_options)

    async def run(self, *, clipId: str, name: str, description: Optional[str] = None, is_public: Optional[bool] = None, persona_type: Optional[str] = None, vox_audio_id: Optional[str] = None, vocal_start_s: Optional[float] = None, vocal_end_s: Optional[float] = None, user_input_styles: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            clipId: Source clip ID providing the voice
            name: Persona name
            description: Persona description, e.g. "soulful R&B voice"
            is_public: Whether the persona is public, default false
            persona_type: Persona type, e.g. vox (voice)
            vox_audio_id: Vox audio ID (source for extracting the voice)
            vocal_start_s: Vocal segment start (seconds)
            vocal_end_s: Vocal segment end (seconds)
            user_input_styles: Style description, e.g. "soulful vocals, R&B, smooth harmonies"
        """
        return await self._run(
            clean({"clipId": clipId, "name": name, "description": description, "is_public": is_public, "persona_type": persona_type, "vox_audio_id": vox_audio_id, "vocal_start_s": vocal_start_s, "vocal_end_s": vocal_end_s, "user_input_styles": user_input_styles}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSunoPlaylistCreate(AsyncTaskCapability):
    """Suno — Create Inspiration Playlist.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/playlist-create", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="playlist_create")

    async def submit(self, *, clipIds: List[Any], name: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            clipIds: Inspiration clip IDs (1-4, same account; used as account anchor)
            name: Playlist name, default "Untitled"
        """
        return await self._submit(clean({"clipIds": clipIds, "name": name}, extra), request_options)

    async def run(self, *, clipIds: List[Any], name: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            clipIds: Inspiration clip IDs (1-4, same account; used as account anchor)
            name: Playlist name, default "Untitled"
        """
        return await self._run(
            clean({"clipIds": clipIds, "name": name}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSunoRemaster(AsyncTaskCapability):
    """Suno — Remaster.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/remaster", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="remaster")

    async def submit(self, *, clipId: str, modelName: str, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            clipId: ID of the clip to remaster
            modelName: chirp-carp (V5, recommended) / chirp-bass (V4.5+)
        """
        return await self._submit(clean({"clipId": clipId, "modelName": modelName}, extra), request_options)

    async def run(self, *, clipId: str, modelName: str, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            clipId: ID of the clip to remaster
            modelName: chirp-carp (V5, recommended) / chirp-bass (V4.5+)
        """
        return await self._run(
            clean({"clipId": clipId, "modelName": modelName}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSunoReplaceAuto(AsyncTaskCapability):
    """Suno — Replace & Auto-merge.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/replace-auto", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="replace_auto")

    async def submit(self, *, taskId: str, clipId: str, rangeStartS: float, rangeEndS: float, infillLyrics: str, tags: Optional[str] = None, title: Optional[str] = None, infillType: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            taskId: Task ID the source song belongs to — source: the taskId returned by the prior generation task (that response’s data.id)
            clipId: Source song clip ID to edit — source: a song id from that taskId’s result (becomes this edit’s edit_session_id)
            rangeStartS: Start second of the section to replace — source: chosen by you, must fall within the source track
            rangeEndS: End second of the section to replace — source: chosen by you, must be greater than rangeStartS
            infillLyrics: New lyrics for the replaced section — source: your input (echoed to result concat_history.infill_lyrics)
            tags: Style tags — source: your input, shapes the replaced section’s style (written to result metadata.tags)
            title: New song title — source: your input (echoed in data.param.title; the finished song.title may keep the original name)
            infillType: smart (default, smart stitching) / classic / fixed — source: your choice
        """
        return await self._submit(clean({"taskId": taskId, "clipId": clipId, "rangeStartS": rangeStartS, "rangeEndS": rangeEndS, "infillLyrics": infillLyrics, "tags": tags, "title": title, "infillType": infillType}, extra), request_options)

    async def run(self, *, taskId: str, clipId: str, rangeStartS: float, rangeEndS: float, infillLyrics: str, tags: Optional[str] = None, title: Optional[str] = None, infillType: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            taskId: Task ID the source song belongs to — source: the taskId returned by the prior generation task (that response’s data.id)
            clipId: Source song clip ID to edit — source: a song id from that taskId’s result (becomes this edit’s edit_session_id)
            rangeStartS: Start second of the section to replace — source: chosen by you, must fall within the source track
            rangeEndS: End second of the section to replace — source: chosen by you, must be greater than rangeStartS
            infillLyrics: New lyrics for the replaced section — source: your input (echoed to result concat_history.infill_lyrics)
            tags: Style tags — source: your input, shapes the replaced section’s style (written to result metadata.tags)
            title: New song title — source: your input (echoed in data.param.title; the finished song.title may keep the original name)
            infillType: smart (default, smart stitching) / classic / fixed — source: your choice
        """
        return await self._run(
            clean({"taskId": taskId, "clipId": clipId, "rangeStartS": rangeStartS, "rangeEndS": rangeEndS, "infillLyrics": infillLyrics, "tags": tags, "title": title, "infillType": infillType}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSunoReplaceMerge(AsyncTaskCapability):
    """Suno — Merge Clips.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/replace-merge", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="replace_merge")

    async def submit(self, *, clipId: str, editSessionId: str, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            clipId: Clip ID to merge
            editSessionId: Edit session ID (from a replace_section task)
        """
        return await self._submit(clean({"clipId": clipId, "editSessionId": editSessionId}, extra), request_options)

    async def run(self, *, clipId: str, editSessionId: str, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            clipId: Clip ID to merge
            editSessionId: Edit session ID (from a replace_section task)
        """
        return await self._run(
            clean({"clipId": clipId, "editSessionId": editSessionId}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSunoReplaceSection(AsyncTaskCapability):
    """Suno — Replace Section.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/replace-section", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="replace_section")

    async def submit(self, *, taskId: str, clipId: str, rangeStartS: float, rangeEndS: float, infillLyrics: str, tags: Optional[str] = None, title: Optional[str] = None, infillType: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            taskId: Task ID the source song belongs to
            clipId: Source song clip ID
            rangeStartS: Start second of the section to replace
            rangeEndS: End second of the section to replace
            infillLyrics: New lyrics for the replaced section
            tags: Style tags
            title: Song title
            infillType: smart (default) / classic / fixed
        """
        return await self._submit(clean({"taskId": taskId, "clipId": clipId, "rangeStartS": rangeStartS, "rangeEndS": rangeEndS, "infillLyrics": infillLyrics, "tags": tags, "title": title, "infillType": infillType}, extra), request_options)

    async def run(self, *, taskId: str, clipId: str, rangeStartS: float, rangeEndS: float, infillLyrics: str, tags: Optional[str] = None, title: Optional[str] = None, infillType: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            taskId: Task ID the source song belongs to
            clipId: Source song clip ID
            rangeStartS: Start second of the section to replace
            rangeEndS: End second of the section to replace
            infillLyrics: New lyrics for the replaced section
            tags: Style tags
            title: Song title
            infillType: smart (default) / classic / fixed
        """
        return await self._run(
            clean({"taskId": taskId, "clipId": clipId, "rangeStartS": rangeStartS, "rangeEndS": rangeEndS, "infillLyrics": infillLyrics, "tags": tags, "title": title, "infillType": infillType}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSunoSample(AsyncTaskCapability):
    """Suno — Sample.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/sample", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="sample")

    async def submit(self, *, model: str, clipId: str, rangeStartS: float, rangeEndS: float, styleWeight: Optional[float] = None, audioWeight: Optional[float] = None, weirdnessConstraint: Optional[float] = None, personaId: Optional[str] = None, artistClipId: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Model version (v6 recommended)
            clipId: Source clip ID
            rangeStartS: Sample start second
            rangeEndS: Sample end second
            styleWeight: Style weight; higher sticks closer to tags
            audioWeight: Original-audio influence weight (for audio-based tasks)
            weirdnessConstraint: Creativity / weirdness; higher is bolder
            personaId: Voice persona ID (sing with a persona)
            artistClipId: Reference clip ID for style
        """
        return await self._submit(clean({"model": model, "clipId": clipId, "rangeStartS": rangeStartS, "rangeEndS": rangeEndS, "styleWeight": styleWeight, "audioWeight": audioWeight, "weirdnessConstraint": weirdnessConstraint, "personaId": personaId, "artistClipId": artistClipId}, extra), request_options)

    async def run(self, *, model: str, clipId: str, rangeStartS: float, rangeEndS: float, styleWeight: Optional[float] = None, audioWeight: Optional[float] = None, weirdnessConstraint: Optional[float] = None, personaId: Optional[str] = None, artistClipId: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Model version (v6 recommended)
            clipId: Source clip ID
            rangeStartS: Sample start second
            rangeEndS: Sample end second
            styleWeight: Style weight; higher sticks closer to tags
            audioWeight: Original-audio influence weight (for audio-based tasks)
            weirdnessConstraint: Creativity / weirdness; higher is bolder
            personaId: Voice persona ID (sing with a persona)
            artistClipId: Reference clip ID for style
        """
        return await self._run(
            clean({"model": model, "clipId": clipId, "rangeStartS": rangeStartS, "rangeEndS": rangeEndS, "styleWeight": styleWeight, "audioWeight": audioWeight, "weirdnessConstraint": weirdnessConstraint, "personaId": personaId, "artistClipId": artistClipId}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSunoSound(AsyncTaskCapability):
    """Suno — Generate Sound Effect.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/sound", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="sound")

    async def submit(self, *, model: str, sound: Dict[str, Any], request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Model version (v6 recommended)
            sound: Sound object with sub-fields description / type / key / bpm (see below)
        """
        return await self._submit(clean({"model": model, "sound": sound}, extra), request_options)

    async def run(self, *, model: str, sound: Dict[str, Any], request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Model version (v6 recommended)
            sound: Sound object with sub-fields description / type / key / bpm (see below)
        """
        return await self._run(
            clean({"model": model, "sound": sound}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSunoUpload(AsyncTaskCapability):
    """Suno — Upload Audio.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/upload", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="upload")

    async def submit(self, *, audioUrl: str, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            audioUrl: Downloadable audio URL
        """
        return await self._submit(clean({"audioUrl": audioUrl}, extra), request_options)

    async def run(self, *, audioUrl: str, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            audioUrl: Downloadable audio URL
        """
        return await self._run(
            clean({"audioUrl": audioUrl}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSunoUploadCover(AsyncTaskCapability):
    """Suno — Cover Uploaded Audio.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/upload-cover", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="upload_cover")

    async def submit(self, *, model: str, audioUrl: str, customMode: Optional[bool] = None, prompt: Optional[str] = None, tags: Optional[str] = None, title: Optional[str] = None, vocalGender: Optional[Literal["m", "f"]] = None, makeInstrumental: Optional[bool] = None, styleWeight: Optional[float] = None, audioWeight: Optional[float] = None, weirdnessConstraint: Optional[float] = None, personaId: Optional[str] = None, artistClipId: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Model version (v6 recommended)
            audioUrl: Downloadable URL of your uploaded audio
            customMode: Custom mode: when true, prompt is exact lyrics; when false, a style description
            prompt: Style / rework description, e.g. "make it a female reggae voice"
            tags: Target style tags, e.g. Hip-Hop/Rap, Happy
            title: Song title
            vocalGender: Vocal gender: m (male) / f (female)
            makeInstrumental: Instrumental only (no vocals), default false
            styleWeight: Style weight; higher sticks closer to tags
            audioWeight: Original-audio influence weight (for audio-based tasks)
            weirdnessConstraint: Creativity / weirdness; higher is bolder
            personaId: Voice persona ID (sing with a persona)
            artistClipId: Reference clip ID for style
        """
        return await self._submit(clean({"model": model, "audioUrl": audioUrl, "customMode": customMode, "prompt": prompt, "tags": tags, "title": title, "vocalGender": vocalGender, "makeInstrumental": makeInstrumental, "styleWeight": styleWeight, "audioWeight": audioWeight, "weirdnessConstraint": weirdnessConstraint, "personaId": personaId, "artistClipId": artistClipId}, extra), request_options)

    async def run(self, *, model: str, audioUrl: str, customMode: Optional[bool] = None, prompt: Optional[str] = None, tags: Optional[str] = None, title: Optional[str] = None, vocalGender: Optional[Literal["m", "f"]] = None, makeInstrumental: Optional[bool] = None, styleWeight: Optional[float] = None, audioWeight: Optional[float] = None, weirdnessConstraint: Optional[float] = None, personaId: Optional[str] = None, artistClipId: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Model version (v6 recommended)
            audioUrl: Downloadable URL of your uploaded audio
            customMode: Custom mode: when true, prompt is exact lyrics; when false, a style description
            prompt: Style / rework description, e.g. "make it a female reggae voice"
            tags: Target style tags, e.g. Hip-Hop/Rap, Happy
            title: Song title
            vocalGender: Vocal gender: m (male) / f (female)
            makeInstrumental: Instrumental only (no vocals), default false
            styleWeight: Style weight; higher sticks closer to tags
            audioWeight: Original-audio influence weight (for audio-based tasks)
            weirdnessConstraint: Creativity / weirdness; higher is bolder
            personaId: Voice persona ID (sing with a persona)
            artistClipId: Reference clip ID for style
        """
        return await self._run(
            clean({"model": model, "audioUrl": audioUrl, "customMode": customMode, "prompt": prompt, "tags": tags, "title": title, "vocalGender": vocalGender, "makeInstrumental": makeInstrumental, "styleWeight": styleWeight, "audioWeight": audioWeight, "weirdnessConstraint": weirdnessConstraint, "personaId": personaId, "artistClipId": artistClipId}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSunoUploadExtend(AsyncTaskCapability):
    """Suno — Extend Uploaded Audio.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/upload-extend", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="upload_extend")

    async def submit(self, *, model: str, audioUrl: str, continueAt: Optional[float] = None, customMode: Optional[bool] = None, prompt: Optional[str] = None, tags: Optional[str] = None, negativeTags: Optional[Union[str, List[Any]]] = None, title: Optional[str] = None, makeInstrumental: Optional[bool] = None, styleWeight: Optional[float] = None, audioWeight: Optional[float] = None, weirdnessConstraint: Optional[float] = None, personaId: Optional[str] = None, artistClipId: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Model version (v6 recommended)
            audioUrl: Downloadable URL of your uploaded audio
            continueAt: Second in the uploaded audio to continue from
            customMode: Custom mode: when true, prompt is exact lyrics; when false, a style description
            prompt: Style description or lyrics (depends on customMode)
            tags: Style tags, e.g. Happy, Party
            negativeTags: Style tags to exclude
            title: Song title
            makeInstrumental: Instrumental only (no vocals), default false
            styleWeight: Style weight; higher sticks closer to tags
            audioWeight: Original-audio influence weight (for audio-based tasks)
            weirdnessConstraint: Creativity / weirdness; higher is bolder
            personaId: Voice persona ID (sing with a persona)
            artistClipId: Reference clip ID for style
        """
        return await self._submit(clean({"model": model, "audioUrl": audioUrl, "continueAt": continueAt, "customMode": customMode, "prompt": prompt, "tags": tags, "negativeTags": negativeTags, "title": title, "makeInstrumental": makeInstrumental, "styleWeight": styleWeight, "audioWeight": audioWeight, "weirdnessConstraint": weirdnessConstraint, "personaId": personaId, "artistClipId": artistClipId}, extra), request_options)

    async def run(self, *, model: str, audioUrl: str, continueAt: Optional[float] = None, customMode: Optional[bool] = None, prompt: Optional[str] = None, tags: Optional[str] = None, negativeTags: Optional[Union[str, List[Any]]] = None, title: Optional[str] = None, makeInstrumental: Optional[bool] = None, styleWeight: Optional[float] = None, audioWeight: Optional[float] = None, weirdnessConstraint: Optional[float] = None, personaId: Optional[str] = None, artistClipId: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Model version (v6 recommended)
            audioUrl: Downloadable URL of your uploaded audio
            continueAt: Second in the uploaded audio to continue from
            customMode: Custom mode: when true, prompt is exact lyrics; when false, a style description
            prompt: Style description or lyrics (depends on customMode)
            tags: Style tags, e.g. Happy, Party
            negativeTags: Style tags to exclude
            title: Song title
            makeInstrumental: Instrumental only (no vocals), default false
            styleWeight: Style weight; higher sticks closer to tags
            audioWeight: Original-audio influence weight (for audio-based tasks)
            weirdnessConstraint: Creativity / weirdness; higher is bolder
            personaId: Voice persona ID (sing with a persona)
            artistClipId: Reference clip ID for style
        """
        return await self._run(
            clean({"model": model, "audioUrl": audioUrl, "continueAt": continueAt, "customMode": customMode, "prompt": prompt, "tags": tags, "negativeTags": negativeTags, "title": title, "makeInstrumental": makeInstrumental, "styleWeight": styleWeight, "audioWeight": audioWeight, "weirdnessConstraint": weirdnessConstraint, "personaId": personaId, "artistClipId": artistClipId}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSunoUpsampleTags(AsyncTaskCapability):
    """Suno — Enhance Tags.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/upsample-tags", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="upsample_tags")

    async def submit(self, *, prompt: str, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            prompt: Style tags/description to enhance
        """
        return await self._submit(clean({"prompt": prompt}, extra), request_options)

    async def run(self, *, prompt: str, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            prompt: Style tags/description to enhance
        """
        return await self._run(
            clean({"prompt": prompt}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSunoUseStylesLyrics(AsyncTaskCapability):
    """Suno — Reuse Style with New Lyrics.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/use-styles-lyrics", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="use_styles_lyrics")

    async def submit(self, *, model: str, clipId: str, prompt: str, styleWeight: Optional[float] = None, audioWeight: Optional[float] = None, weirdnessConstraint: Optional[float] = None, personaId: Optional[str] = None, artistClipId: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Model version (v6 recommended)
            clipId: Source clip ID providing the style
            prompt: New lyrics
            styleWeight: Style weight; higher sticks closer to tags
            audioWeight: Original-audio influence weight (for audio-based tasks)
            weirdnessConstraint: Creativity / weirdness; higher is bolder
            personaId: Voice persona ID (sing with a persona)
            artistClipId: Reference clip ID for style
        """
        return await self._submit(clean({"model": model, "clipId": clipId, "prompt": prompt, "styleWeight": styleWeight, "audioWeight": audioWeight, "weirdnessConstraint": weirdnessConstraint, "personaId": personaId, "artistClipId": artistClipId}, extra), request_options)

    async def run(self, *, model: str, clipId: str, prompt: str, styleWeight: Optional[float] = None, audioWeight: Optional[float] = None, weirdnessConstraint: Optional[float] = None, personaId: Optional[str] = None, artistClipId: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Model version (v6 recommended)
            clipId: Source clip ID providing the style
            prompt: New lyrics
            styleWeight: Style weight; higher sticks closer to tags
            audioWeight: Original-audio influence weight (for audio-based tasks)
            weirdnessConstraint: Creativity / weirdness; higher is bolder
            personaId: Voice persona ID (sing with a persona)
            artistClipId: Reference clip ID for style
        """
        return await self._run(
            clean({"model": model, "clipId": clipId, "prompt": prompt, "styleWeight": styleWeight, "audioWeight": audioWeight, "weirdnessConstraint": weirdnessConstraint, "personaId": personaId, "artistClipId": artistClipId}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSunoVideoStandalone(AsyncTaskCapability):
    """Suno — Standalone Video.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/video-standalone", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="videoStandaloneGenerate")

    async def submit(self, *, prompt: str, duration: Optional[int] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            prompt: Video scene description
            duration: Duration (sec), 5-30, default 5
        """
        return await self._submit(clean({"prompt": prompt, "duration": duration}, extra), request_options)

    async def run(self, *, prompt: str, duration: Optional[int] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            prompt: Video scene description
            duration: Duration (sec), 5-30, default 5
        """
        return await self._run(
            clean({"prompt": prompt, "duration": duration}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSunoVoicePersonaComplete(AsyncTaskCapability):
    """Suno — Voice Persona ②: Complete.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/voice-persona-complete", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="voicePersona_complete")

    async def submit(self, *, taskId: str, verificationAudioUrl: str, name: str, description: Optional[str] = None, isPublic: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            taskId: Session taskId returned by voicePersona_init
            verificationAudioUrl: URL of the recording reading the verification phrase
            name: Persona name
            description: Persona description (optional)
            isPublic: Whether the persona is public, default false
        """
        return await self._submit(clean({"taskId": taskId, "verificationAudioUrl": verificationAudioUrl, "name": name, "description": description, "isPublic": isPublic}, extra), request_options)

    async def run(self, *, taskId: str, verificationAudioUrl: str, name: str, description: Optional[str] = None, isPublic: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            taskId: Session taskId returned by voicePersona_init
            verificationAudioUrl: URL of the recording reading the verification phrase
            name: Persona name
            description: Persona description (optional)
            isPublic: Whether the persona is public, default false
        """
        return await self._run(
            clean({"taskId": taskId, "verificationAudioUrl": verificationAudioUrl, "name": name, "description": description, "isPublic": isPublic}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncSunoVoicePersonaInit(AsyncTaskCapability):
    """Suno — Voice Persona ①: Init.

    ``POST /api/octoway/generator/suno``
    """

    D = Descriptor(id="suno/voice-persona-init", mode="async", method="POST", path="/api/octoway/generator/suno", query_path="/api/octoway/info/suno?id={id}", content_type="application/json", task="voicePersona_init")

    async def submit(self, *, voiceAudioUrl: str, language: str, vocalStartS: Optional[float] = None, vocalEndS: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            voiceAudioUrl: Downloadable URL of your voice audio (WAV/MP3)
            language: Verification-phrase language: zh/en/ja/ko/es/fr/de/pt/ru/hi
            vocalStartS: Vocal extraction start second, default 0
            vocalEndS: Vocal extraction end second, default auto-detected
        """
        return await self._submit(clean({"voiceAudioUrl": voiceAudioUrl, "language": language, "vocalStartS": vocalStartS, "vocalEndS": vocalEndS}, extra), request_options)

    async def run(self, *, voiceAudioUrl: str, language: str, vocalStartS: Optional[float] = None, vocalEndS: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            voiceAudioUrl: Downloadable URL of your voice audio (WAV/MP3)
            language: Verification-phrase language: zh/en/ja/ko/es/fr/de/pt/ru/hi
            vocalStartS: Vocal extraction start second, default 0
            vocalEndS: Vocal extraction end second, default auto-detected
        """
        return await self._run(
            clean({"voiceAudioUrl": voiceAudioUrl, "language": language, "vocalStartS": vocalStartS, "vocalEndS": vocalEndS}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncTtsSynthesize(AsyncDirectCapability):
    """Text to speech.

    ``POST /v1/tts``
    """

    D = Descriptor(id="tts/synthesize", mode="sync", method="POST", path="/v1/tts", content_type="application/json")

    async def run(self, *, text: Optional[str] = None, segments: Optional[List[Any]] = None, voice: Optional[str] = None, format: Optional[str] = None, rate: Optional[str] = None, pitch: Optional[str] = None, volume: Optional[str] = None, subtitle: Optional[bool] = None, model: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> Any:
        """Send the request and return the result directly (no polling).

        Args:
            text: Text to synthesize (long text is auto-segmented and stitched); up to ~256KB. Mutually exclusive with segments
            segments: Per-sentence rate / pitch / volume — see “Per-sentence control”. Mutually exclusive with text, max 200 segments
            voice: Voice — use a shortName from GET /v1/tts/voices; if set it must be a supported voice
            format: Output format: mp3 (default) / mp3-high / webm (web playback, max 2000 chars per request) — see “Output formats”
            rate: Rate: x-slow / slow / medium / fast / x-fast / default, or percentage +40% / -20%, or a multiplier like 1.0
            pitch: Pitch: x-low ~ x-high / default, or a signed offset +2st / -5Hz / +10%, or an absolute value like 150Hz
            volume: Volume: silent / x-soft / soft / medium / loud / x-loud / default, or +20% / +6dB / 0–100
            subtitle: Also return an SRT subtitle strictly aligned to the audio — see “Subtitles”. No extra charge
            model: Omit (or edge) for the default channel described in this table; set a Qwen model id to switch — its params are in the “Qwen models” tab. Case-sensitive
        """
        return await self._run(clean({"text": text, "segments": segments, "voice": voice, "format": format, "rate": rate, "pitch": pitch, "volume": volume, "subtitle": subtitle, "model": model}, extra), request_options)


class AsyncVeoFast(AsyncTaskCapability):
    """Google Veo — Text to Video (Fast).

    ``POST /api/octoway/generator/veo``
    """

    D = Descriptor(id="veo/fast", mode="async", method="POST", path="/api/octoway/generator/veo", query_path="/api/octoway/info/veo?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: str, aspectRatio: Optional[str] = None, duration: Optional[int] = None, hd: Optional[bool] = None, enableTranslation: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: veo-3.1-fast
            prompt: Video description
            aspectRatio: Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (each maps to a fixed resolution; see the size table; resolution auto-selected, no extra charge)
            duration: Duration (sec) 4 / 6 / 8, default 6
            hd: 720P by default; true outputs 1080P (extra +20)
            enableTranslation: Translate the prompt, default false
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "aspectRatio": aspectRatio, "duration": duration, "hd": hd, "enableTranslation": enableTranslation}, extra), request_options)

    async def run(self, *, model: str, prompt: str, aspectRatio: Optional[str] = None, duration: Optional[int] = None, hd: Optional[bool] = None, enableTranslation: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: veo-3.1-fast
            prompt: Video description
            aspectRatio: Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (each maps to a fixed resolution; see the size table; resolution auto-selected, no extra charge)
            duration: Duration (sec) 4 / 6 / 8, default 6
            hd: 720P by default; true outputs 1080P (extra +20)
            enableTranslation: Translate the prompt, default false
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "aspectRatio": aspectRatio, "duration": duration, "hd": hd, "enableTranslation": enableTranslation}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncVeoFrames(AsyncTaskCapability):
    """Google Veo — First/Last Frame Video.

    ``POST /api/octoway/generator/veo``
    """

    D = Descriptor(id="veo/frames", mode="async", method="POST", path="/api/octoway/generator/veo", query_path="/api/octoway/info/veo?id={id}", content_type="application/json")

    async def submit(self, *, model: str, firstFrameUrl: str, lastFrameUrl: str, prompt: Optional[str] = None, duration: Optional[int] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: veo-3.1 / veo-3.1-fast
            firstFrameUrl: First frame image URL
            lastFrameUrl: Last frame image URL
            prompt: Transition description
            duration: Duration (sec) 4 / 6 / 8
        """
        return await self._submit(clean({"model": model, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "prompt": prompt, "duration": duration}, extra), request_options)

    async def run(self, *, model: str, firstFrameUrl: str, lastFrameUrl: str, prompt: Optional[str] = None, duration: Optional[int] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: veo-3.1 / veo-3.1-fast
            firstFrameUrl: First frame image URL
            lastFrameUrl: Last frame image URL
            prompt: Transition description
            duration: Duration (sec) 4 / 6 / 8
        """
        return await self._run(
            clean({"model": model, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "prompt": prompt, "duration": duration}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncVeoImageToVideo(AsyncTaskCapability):
    """Google Veo — Image to Video.

    ``POST /api/octoway/generator/veo``
    """

    D = Descriptor(id="veo/image-to-video", mode="async", method="POST", path="/api/octoway/generator/veo", query_path="/api/octoway/info/veo?id={id}", content_type="application/json")

    async def submit(self, *, model: str, imageUrls: List[str], prompt: Optional[str] = None, aspectRatio: Optional[str] = None, duration: Optional[int] = None, enableTranslation: Optional[bool] = None, enableExtendImg: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: veo-3.1-standard
            imageUrls: Input images (required)
            prompt: Video description
            aspectRatio: Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (each maps to a fixed resolution; see the size table; resolution auto-selected, no extra charge)
            duration: Duration (sec) 4 / 6 / 8, default 6
            enableTranslation: Translate the prompt, default false
            enableExtendImg: Extend the input image, default false
        """
        return await self._submit(clean({"model": model, "imageUrls": imageUrls, "prompt": prompt, "aspectRatio": aspectRatio, "duration": duration, "enableTranslation": enableTranslation, "enableExtendImg": enableExtendImg}, extra), request_options)

    async def run(self, *, model: str, imageUrls: List[str], prompt: Optional[str] = None, aspectRatio: Optional[str] = None, duration: Optional[int] = None, enableTranslation: Optional[bool] = None, enableExtendImg: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: veo-3.1-standard
            imageUrls: Input images (required)
            prompt: Video description
            aspectRatio: Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (each maps to a fixed resolution; see the size table; resolution auto-selected, no extra charge)
            duration: Duration (sec) 4 / 6 / 8, default 6
            enableTranslation: Translate the prompt, default false
            enableExtendImg: Extend the input image, default false
        """
        return await self._run(
            clean({"model": model, "imageUrls": imageUrls, "prompt": prompt, "aspectRatio": aspectRatio, "duration": duration, "enableTranslation": enableTranslation, "enableExtendImg": enableExtendImg}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncVeoTextToVideo(AsyncTaskCapability):
    """Google Veo — Text to Video (Standard).

    ``POST /api/octoway/generator/veo``
    """

    D = Descriptor(id="veo/text-to-video", mode="async", method="POST", path="/api/octoway/generator/veo", query_path="/api/octoway/info/veo?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: str, aspectRatio: Optional[str] = None, duration: Optional[int] = None, hd: Optional[bool] = None, enableTranslation: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: veo-3.1
            prompt: Video description
            aspectRatio: Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (each maps to a fixed resolution; see the size table; resolution auto-selected, no extra charge)
            duration: Duration (sec) 4 / 6 / 8, default 6
            hd: 1080P output (extra +20)
            enableTranslation: Translate the prompt, default false
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "aspectRatio": aspectRatio, "duration": duration, "hd": hd, "enableTranslation": enableTranslation}, extra), request_options)

    async def run(self, *, model: str, prompt: str, aspectRatio: Optional[str] = None, duration: Optional[int] = None, hd: Optional[bool] = None, enableTranslation: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: veo-3.1
            prompt: Video description
            aspectRatio: Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (each maps to a fixed resolution; see the size table; resolution auto-selected, no extra charge)
            duration: Duration (sec) 4 / 6 / 8, default 6
            hd: 1080P output (extra +20)
            enableTranslation: Translate the prompt, default false
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "aspectRatio": aspectRatio, "duration": duration, "hd": hd, "enableTranslation": enableTranslation}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncViduImageImageToImage(AsyncTaskCapability):
    """Vidu Image — Reference to Image.

    ``POST /api/octoway/generator/vidu``
    """

    D = Descriptor(id="vidu-image/image-to-image", mode="async", method="POST", path="/api/octoway/generator/vidu", query_path="/api/octoway/info/vidu?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: Optional[str] = None, imageUrls: List[Any], resolution: Optional[str] = None, aspectRatio: Optional[str] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: vidu-image-q2
            prompt: Image description (optional)
            imageUrls: Reference image URL array (publicly reachable); limit per the table
            resolution: 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by vidu-image-q2 (others use the default output and reject it)
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "resolution": resolution, "aspectRatio": aspectRatio, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options)

    async def run(self, *, model: str, prompt: Optional[str] = None, imageUrls: List[Any], resolution: Optional[str] = None, aspectRatio: Optional[str] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: vidu-image-q2
            prompt: Image description (optional)
            imageUrls: Reference image URL array (publicly reachable); limit per the table
            resolution: 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by vidu-image-q2 (others use the default output and reject it)
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "resolution": resolution, "aspectRatio": aspectRatio, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncViduImageTextToImage(AsyncTaskCapability):
    """Vidu Image — Text to Image.

    ``POST /api/octoway/generator/vidu``
    """

    D = Descriptor(id="vidu-image/text-to-image", mode="async", method="POST", path="/api/octoway/generator/vidu", query_path="/api/octoway/info/vidu?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: str, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: vidu-image-q2
            prompt: Image description
            resolution: 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by vidu-image-q2 (others use the default output and reject it)
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "resolution": resolution, "aspectRatio": aspectRatio, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options)

    async def run(self, *, model: str, prompt: str, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, negativePrompt: Optional[str] = None, seed: Optional[int] = None, enhancePrompt: Optional[bool] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: vidu-image-q2
            prompt: Image description
            resolution: 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by vidu-image-q2 (others use the default output and reject it)
            aspectRatio: Aspect ratio, e.g. 1:1 / 16:9 / 9:16
            negativePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
            seed: Negative prompt / random seed / auto-enhance prompt (optional)
            enhancePrompt: Negative prompt / random seed / auto-enhance prompt (optional)
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "resolution": resolution, "aspectRatio": aspectRatio, "negativePrompt": negativePrompt, "seed": seed, "enhancePrompt": enhancePrompt}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncViduImageToVideo(AsyncTaskCapability):
    """Vidu — Image / First-Last Frame Video.

    ``POST /api/octoway/generator/vidu``
    """

    D = Descriptor(id="vidu/image-to-video", mode="async", method="POST", path="/api/octoway/generator/vidu", query_path="/api/octoway/info/vidu?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: Optional[str] = None, firstFrameUrl: str, lastFrameUrl: Optional[str] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: vidu-q4-preview / vidu-q3-pro / vidu-q3-turbo / vidu-q2-pro / vidu-q2-turbo (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            firstFrameUrl: First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls
            lastFrameUrl: Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options)

    async def run(self, *, model: str, prompt: Optional[str] = None, firstFrameUrl: str, lastFrameUrl: Optional[str] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: vidu-q4-preview / vidu-q3-pro / vidu-q3-turbo / vidu-q2-pro / vidu-q2-turbo (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            firstFrameUrl: First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls
            lastFrameUrl: Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncViduReferenceToVideo(AsyncTaskCapability):
    """Vidu — Reference to Video.

    ``POST /api/octoway/generator/vidu``
    """

    D = Descriptor(id="vidu/reference-to-video", mode="async", method="POST", path="/api/octoway/generator/vidu", query_path="/api/octoway/info/vidu?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[Any]] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: vidu-q4-preview / vidu-q3 / vidu-q3-turbo / vidu-q3-mix / vidu-q3-ad / vidu-q3-drama / vidu-q2 / vidu-q2-pro (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            imageUrls: Reference image URL array (≤7, publicly reachable); send at least one of imageUrls / videoUrls
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio, e.g. 16:9 / 9:16 / 1:1
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options)

    async def run(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[Any]] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: vidu-q4-preview / vidu-q3 / vidu-q3-turbo / vidu-q3-mix / vidu-q3-ad / vidu-q3-drama / vidu-q2 / vidu-q2-pro (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            imageUrls: Reference image URL array (≤7, publicly reachable); send at least one of imageUrls / videoUrls
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio, e.g. 16:9 / 9:16 / 1:1
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncViduTextToVideo(AsyncTaskCapability):
    """Vidu — Text to Video.

    ``POST /api/octoway/generator/vidu``
    """

    D = Descriptor(id="vidu/text-to-video", mode="async", method="POST", path="/api/octoway/generator/vidu", query_path="/api/octoway/info/vidu?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: str, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: vidu-q3-pro / vidu-q3-turbo / vidu-q2 (see the sub-model table below)
            prompt: Video description (required for text-to-video)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio, e.g. 16:9 / 9:16 / 1:1
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options)

    async def run(self, *, model: str, prompt: str, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: vidu-q3-pro / vidu-q3-turbo / vidu-q2 (see the sub-model table below)
            prompt: Video description (required for text-to-video)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio, e.g. 16:9 / 9:16 / 1:1
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncViralCloneMotion(AsyncTaskCapability):
    """Viral Clone — Motion clone.

    ``POST /api/octoway/generator/viralclone``
    """

    D = Descriptor(id="viral-clone/motion", mode="async", method="POST", path="/api/octoway/generator/viralclone", query_path="/api/octoway/info/viralclone?id={id}", content_type="application/json")

    async def submit(self, *, model: str, cloneMode: Optional[str] = None, videoUrls: List[str], duration: float, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, prompt: Optional[str] = None, imageUrls: Optional[List[str]] = None, productName: Optional[str] = None, productDescription: Optional[str] = None, personaImages: Optional[List[str]] = None, personaGender: Optional[str] = None, personaAge: Optional[str] = None, personaEthnicity: Optional[str] = None, personaBodyType: Optional[str] = None, outfitUrls: Optional[List[str]] = None, backgroundUrls: Optional[List[str]] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: viral-clone-flash (advanced) / viral-clone-pro (pro)
            cloneMode: Clone type; motion on this page (defaults to script when omitted)
            videoUrls: Viral reference video URL, exactly 1 (must be publicly accessible)
            duration: Use the reference video length (seconds, rounded up): the result follows the reference video; this is used for billing only. flash ≤15, pro ≤30
            resolution: 720P (default) / 1080P
            aspectRatio: 9:16 / 16:9 / 3:4 / 4:3 / 1:1 / 21:9; pro also accepts adaptive (match the reference video). Omit to auto-pick 9:16 or 16:9 from the reference video
            prompt: Extra requirements (optional), e.g. scene, mood, selling points
            imageUrls: Product image URLs (optional, ≤10); omit for non-commerce videos
            productName: Product name (optional)
            productDescription: Selling-point description (optional)
            personaImages: Person reference images (optional, ≤10) to set the on-screen person
            personaGender: Model gender: male / female / any
            personaAge: Age group: teenager / youth / middle_aged / senior
            personaEthnicity: Appearance: caucasian / asian / latino / african / middle_eastern
            personaBodyType: Body type: slim / standard / athletic / chubby
            outfitUrls: Outfit reference images (motion clone only, ≤10). With several outfits they are applied in order as the reference video cuts between shots
            backgroundUrls: Background / scene reference images (motion clone only, ≤10)
        """
        return await self._submit(clean({"model": model, "cloneMode": cloneMode, "videoUrls": videoUrls, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "prompt": prompt, "imageUrls": imageUrls, "productName": productName, "productDescription": productDescription, "personaImages": personaImages, "personaGender": personaGender, "personaAge": personaAge, "personaEthnicity": personaEthnicity, "personaBodyType": personaBodyType, "outfitUrls": outfitUrls, "backgroundUrls": backgroundUrls}, extra), request_options)

    async def run(self, *, model: str, cloneMode: Optional[str] = None, videoUrls: List[str], duration: float, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, prompt: Optional[str] = None, imageUrls: Optional[List[str]] = None, productName: Optional[str] = None, productDescription: Optional[str] = None, personaImages: Optional[List[str]] = None, personaGender: Optional[str] = None, personaAge: Optional[str] = None, personaEthnicity: Optional[str] = None, personaBodyType: Optional[str] = None, outfitUrls: Optional[List[str]] = None, backgroundUrls: Optional[List[str]] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: viral-clone-flash (advanced) / viral-clone-pro (pro)
            cloneMode: Clone type; motion on this page (defaults to script when omitted)
            videoUrls: Viral reference video URL, exactly 1 (must be publicly accessible)
            duration: Use the reference video length (seconds, rounded up): the result follows the reference video; this is used for billing only. flash ≤15, pro ≤30
            resolution: 720P (default) / 1080P
            aspectRatio: 9:16 / 16:9 / 3:4 / 4:3 / 1:1 / 21:9; pro also accepts adaptive (match the reference video). Omit to auto-pick 9:16 or 16:9 from the reference video
            prompt: Extra requirements (optional), e.g. scene, mood, selling points
            imageUrls: Product image URLs (optional, ≤10); omit for non-commerce videos
            productName: Product name (optional)
            productDescription: Selling-point description (optional)
            personaImages: Person reference images (optional, ≤10) to set the on-screen person
            personaGender: Model gender: male / female / any
            personaAge: Age group: teenager / youth / middle_aged / senior
            personaEthnicity: Appearance: caucasian / asian / latino / african / middle_eastern
            personaBodyType: Body type: slim / standard / athletic / chubby
            outfitUrls: Outfit reference images (motion clone only, ≤10). With several outfits they are applied in order as the reference video cuts between shots
            backgroundUrls: Background / scene reference images (motion clone only, ≤10)
        """
        return await self._run(
            clean({"model": model, "cloneMode": cloneMode, "videoUrls": videoUrls, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "prompt": prompt, "imageUrls": imageUrls, "productName": productName, "productDescription": productDescription, "personaImages": personaImages, "personaGender": personaGender, "personaAge": personaAge, "personaEthnicity": personaEthnicity, "personaBodyType": personaBodyType, "outfitUrls": outfitUrls, "backgroundUrls": backgroundUrls}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncViralCloneScript(AsyncTaskCapability):
    """Viral Clone — Script clone.

    ``POST /api/octoway/generator/viralclone``
    """

    D = Descriptor(id="viral-clone/script", mode="async", method="POST", path="/api/octoway/generator/viralclone", query_path="/api/octoway/info/viralclone?id={id}", content_type="application/json")

    async def submit(self, *, model: str, cloneMode: Optional[str] = None, videoUrls: List[str], imageUrls: List[str], duration: float, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, prompt: Optional[str] = None, productName: Optional[str] = None, productDescription: Optional[str] = None, personaImages: Optional[List[str]] = None, personaGender: Optional[str] = None, personaAge: Optional[str] = None, personaEthnicity: Optional[str] = None, personaBodyType: Optional[str] = None, language: Optional[str] = None, market: Optional[str] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: viral-clone-flash (advanced) / viral-clone-pro (pro)
            cloneMode: Clone type; script on this page (defaults to script when omitted)
            videoUrls: Viral reference video URL, exactly 1 (must be publicly accessible)
            imageUrls: Product image URLs, 1-10 images
            duration: Output length in seconds: flash 2-15, pro 4-30. Also the billed seconds
            resolution: 720P (default) / 1080P
            aspectRatio: 9:16 / 16:9 / 3:4 / 4:3 / 1:1 / 21:9; pro also accepts adaptive (match the reference video). Omit to auto-pick 9:16 or 16:9 from the reference video
            prompt: Extra requirements (optional), e.g. scene, mood, selling points
            productName: Product name (optional)
            productDescription: Selling-point description (optional)
            personaImages: Person reference images (optional, ≤10) to set the on-screen person
            personaGender: Model gender: male / female / any
            personaAge: Age group: teenager / youth / middle_aged / senior
            personaEthnicity: Appearance: caucasian / asian / latino / african / middle_eastern
            personaBodyType: Body type: slim / standard / athletic / chubby
            language: Voice-over language (script clone only): zh / en / ja / ko / es / pt / de / fr / it / pl / instrumental (no voice-over)
            market: Target market (script clone only), affects localization: north_america / europe / china / japan / korea / sea / brazil
        """
        return await self._submit(clean({"model": model, "cloneMode": cloneMode, "videoUrls": videoUrls, "imageUrls": imageUrls, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "prompt": prompt, "productName": productName, "productDescription": productDescription, "personaImages": personaImages, "personaGender": personaGender, "personaAge": personaAge, "personaEthnicity": personaEthnicity, "personaBodyType": personaBodyType, "language": language, "market": market}, extra), request_options)

    async def run(self, *, model: str, cloneMode: Optional[str] = None, videoUrls: List[str], imageUrls: List[str], duration: float, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, prompt: Optional[str] = None, productName: Optional[str] = None, productDescription: Optional[str] = None, personaImages: Optional[List[str]] = None, personaGender: Optional[str] = None, personaAge: Optional[str] = None, personaEthnicity: Optional[str] = None, personaBodyType: Optional[str] = None, language: Optional[str] = None, market: Optional[str] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: viral-clone-flash (advanced) / viral-clone-pro (pro)
            cloneMode: Clone type; script on this page (defaults to script when omitted)
            videoUrls: Viral reference video URL, exactly 1 (must be publicly accessible)
            imageUrls: Product image URLs, 1-10 images
            duration: Output length in seconds: flash 2-15, pro 4-30. Also the billed seconds
            resolution: 720P (default) / 1080P
            aspectRatio: 9:16 / 16:9 / 3:4 / 4:3 / 1:1 / 21:9; pro also accepts adaptive (match the reference video). Omit to auto-pick 9:16 or 16:9 from the reference video
            prompt: Extra requirements (optional), e.g. scene, mood, selling points
            productName: Product name (optional)
            productDescription: Selling-point description (optional)
            personaImages: Person reference images (optional, ≤10) to set the on-screen person
            personaGender: Model gender: male / female / any
            personaAge: Age group: teenager / youth / middle_aged / senior
            personaEthnicity: Appearance: caucasian / asian / latino / african / middle_eastern
            personaBodyType: Body type: slim / standard / athletic / chubby
            language: Voice-over language (script clone only): zh / en / ja / ko / es / pt / de / fr / it / pl / instrumental (no voice-over)
            market: Target market (script clone only), affects localization: north_america / europe / china / japan / korea / sea / brazil
        """
        return await self._run(
            clean({"model": model, "cloneMode": cloneMode, "videoUrls": videoUrls, "imageUrls": imageUrls, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "prompt": prompt, "productName": productName, "productDescription": productDescription, "personaImages": personaImages, "personaGender": personaGender, "personaAge": personaAge, "personaEthnicity": personaEthnicity, "personaBodyType": personaBodyType, "language": language, "market": market}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncVproImageToVideo(AsyncTaskCapability):
    """VPro Video — Image / First-Last Frame Video.

    ``POST /api/octoway/generator/vpro``
    """

    D = Descriptor(id="vpro/image-to-video", mode="async", method="POST", path="/api/octoway/generator/vpro", query_path="/api/octoway/info/vpro?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: Optional[str] = None, firstFrameUrl: str, lastFrameUrl: Optional[str] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: minimax-h3-v / seedance-2.0 / seedance-2.0-fast / seedance-2.5 (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            firstFrameUrl: First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls
            lastFrameUrl: Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options)

    async def run(self, *, model: str, prompt: Optional[str] = None, firstFrameUrl: str, lastFrameUrl: Optional[str] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: minimax-h3-v / seedance-2.0 / seedance-2.0-fast / seedance-2.5 (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            firstFrameUrl: First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls
            lastFrameUrl: Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "firstFrameUrl": firstFrameUrl, "lastFrameUrl": lastFrameUrl, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncVproReferenceToVideo(AsyncTaskCapability):
    """VPro Video — Reference to Video.

    ``POST /api/octoway/generator/vpro``
    """

    D = Descriptor(id="vpro/reference-to-video", mode="async", method="POST", path="/api/octoway/generator/vpro", query_path="/api/octoway/info/vpro?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[Any]] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: minimax-h3-v / seedance-2.0 / seedance-2.0-fast / seedance-2.5 (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            imageUrls: Reference image URL array (≤7, publicly reachable); send at least one of imageUrls / videoUrls
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio: 21:9 / 16:9 / 4:3 / 1:1 / 3:4 / 9:16
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options)

    async def run(self, *, model: str, prompt: Optional[str] = None, imageUrls: Optional[List[Any]] = None, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: minimax-h3-v / seedance-2.0 / seedance-2.0-fast / seedance-2.5 (see the sub-model table below)
            prompt: Video description (optional; materials can drive generation)
            imageUrls: Reference image URL array (≤7, publicly reachable); send at least one of imageUrls / videoUrls
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio: 21:9 / 16:9 / 4:3 / 1:1 / 3:4 / 9:16
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "imageUrls": imageUrls, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncVproTextToVideo(AsyncTaskCapability):
    """VPro Video — Text to Video.

    ``POST /api/octoway/generator/vpro``
    """

    D = Descriptor(id="vpro/text-to-video", mode="async", method="POST", path="/api/octoway/generator/vpro", query_path="/api/octoway/info/vpro?id={id}", content_type="application/json")

    async def submit(self, *, model: str, prompt: str, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, **extra: Any) -> AsyncTask:
        """Submit only and return a :class:`AsyncTask` right away (use ``task.wait()`` / ``task.get()``).

        Args:
            model: Sub-model: minimax-h3-v / seedance-2.0 / seedance-2.0-fast / seedance-2.5 (see the sub-model table below)
            prompt: Video description (required for text-to-video)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio: 21:9 / 16:9 / 4:3 / 1:1 / 3:4 / 9:16
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return await self._submit(clean({"model": model, "prompt": prompt, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options)

    async def run(self, *, model: str, prompt: str, negativePrompt: Optional[str] = None, duration: Optional[int] = None, resolution: Optional[str] = None, aspectRatio: Optional[str] = None, enhancePrompt: Optional[bool] = None, seed: Optional[int] = None, returnFirstFrame: Optional[bool] = None, returnLastFrame: Optional[bool] = None, returnFrameAtSecond: Optional[float] = None, request_options: Optional[RequestOptions] = None, poll_interval: float = 3.0, max_poll_interval: float = 15.0, wait_timeout: float = 1800.0, on_update: Optional[OnUpdate] = None, **extra: Any) -> TaskResult:
        """Submit and wait for completion (the common case). Raises ``TaskFailedError`` if the task fails.

        Args:
            model: Sub-model: minimax-h3-v / seedance-2.0 / seedance-2.0-fast / seedance-2.5 (see the sub-model table below)
            prompt: Video description (required for text-to-video)
            negativePrompt: Negative prompt (optional)
            duration: Duration (sec), range depends on the sub-model (see table), default 5
            resolution: 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled
            aspectRatio: Aspect ratio: 21:9 / 16:9 / 4:3 / 1:1 / 3:4 / 9:16
            enhancePrompt: Whether to auto-enhance the prompt (optional)
            seed: Random seed (optional)
            returnFirstFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnLastFrame: Also return the first / last / given-second frame image of the result video (optional)
            returnFrameAtSecond: Also return the first / last / given-second frame image of the result video (optional)
        """
        return await self._run(
            clean({"model": model, "prompt": prompt, "negativePrompt": negativePrompt, "duration": duration, "resolution": resolution, "aspectRatio": aspectRatio, "enhancePrompt": enhancePrompt, "seed": seed, "returnFirstFrame": returnFirstFrame, "returnLastFrame": returnLastFrame, "returnFrameAtSecond": returnFrameAtSecond}, extra), request_options,
            poll_interval=poll_interval, max_poll_interval=max_poll_interval, timeout=wait_timeout, on_update=on_update,
        )


class AsyncNsMusicElevenlabs:
    def __init__(self, http: AsyncHttp) -> None:
        self.sound_effect = AsyncElevenlabsSoundEffect(http)


class AsyncNsMusicLyria:
    def __init__(self, http: AsyncHttp) -> None:
        self.music = AsyncLyriaMusic(http)


class AsyncNsMusicMinimaxMusic:
    def __init__(self, http: AsyncHttp) -> None:
        self.music = AsyncMinimaxMusicMusic(http)


class AsyncNsMusicMureka:
    def __init__(self, http: AsyncHttp) -> None:
        self.music = AsyncMurekaMusic(http)


class AsyncNsMusicSuno:
    def __init__(self, http: AsyncHttp) -> None:
        self.add_instrumental = AsyncSunoAddInstrumental(http)
        self.add_vocals = AsyncSunoAddVocals(http)
        self.adjust_speed = AsyncSunoAdjustSpeed(http)
        self.audio_crop = AsyncSunoAudioCrop(http)
        self.audio_fade = AsyncSunoAudioFade(http)
        self.cover = AsyncSunoCover(http)
        self.create = AsyncSunoCreate(http)
        self.custom_model = AsyncSunoCustomModel(http)
        self.download = AsyncSunoDownload(http)
        self.export = AsyncSunoExport(http)
        self.extend = AsyncSunoExtend(http)
        self.gen_stem_all = AsyncSunoGenStemAll(http)
        self.gen_stem_two = AsyncSunoGenStemTwo(http)
        self.image_generate = AsyncSunoImageGenerate(http)
        self.inspiration = AsyncSunoInspiration(http)
        self.lyrics = AsyncSunoLyrics(http)
        self.mashup = AsyncSunoMashup(http)
        self.mashup_lyrics = AsyncSunoMashupLyrics(http)
        self.midi = AsyncSunoMidi(http)
        self.persona = AsyncSunoPersona(http)
        self.playlist_create = AsyncSunoPlaylistCreate(http)
        self.remaster = AsyncSunoRemaster(http)
        self.replace_auto = AsyncSunoReplaceAuto(http)
        self.replace_merge = AsyncSunoReplaceMerge(http)
        self.replace_section = AsyncSunoReplaceSection(http)
        self.sample = AsyncSunoSample(http)
        self.sound = AsyncSunoSound(http)
        self.upload = AsyncSunoUpload(http)
        self.upload_cover = AsyncSunoUploadCover(http)
        self.upload_extend = AsyncSunoUploadExtend(http)
        self.upsample_tags = AsyncSunoUpsampleTags(http)
        self.use_styles_lyrics = AsyncSunoUseStylesLyrics(http)
        self.video_standalone = AsyncSunoVideoStandalone(http)
        self.voice_persona_complete = AsyncSunoVoicePersonaComplete(http)
        self.voice_persona_init = AsyncSunoVoicePersonaInit(http)


class AsyncNsMusic:
    def __init__(self, http: AsyncHttp) -> None:
        self.elevenlabs = AsyncNsMusicElevenlabs(http)
        self.lyria = AsyncNsMusicLyria(http)
        self.minimax_music = AsyncNsMusicMinimaxMusic(http)
        self.mureka = AsyncNsMusicMureka(http)
        self.suno = AsyncNsMusicSuno(http)


class AsyncNsFfmpeg:
    def __init__(self, http: AsyncHttp) -> None:
        self.burn_subtitle = AsyncFfmpegBurnSubtitle(http)
        self.compress = AsyncFfmpegCompress(http)
        self.concat = AsyncFfmpegConcat(http)
        self.concat_transition = AsyncFfmpegConcatTransition(http)
        self.extract_audio = AsyncFfmpegExtractAudio(http)
        self.extract_frame = AsyncFfmpegExtractFrame(http)
        self.frames = AsyncFfmpegFrames(http)
        self.mux = AsyncFfmpegMux(http)
        self.mux_timeline = AsyncFfmpegMuxTimeline(http)
        self.overlay_text = AsyncFfmpegOverlayText(http)
        self.probe = AsyncFfmpegProbe(http)
        self.qc = AsyncFfmpegQc(http)
        self.scale = AsyncFfmpegScale(http)
        self.thumbnail = AsyncFfmpegThumbnail(http)
        self.to_gif = AsyncFfmpegToGif(http)
        self.transcode = AsyncFfmpegTranscode(http)
        self.trim = AsyncFfmpegTrim(http)
        self.upload = AsyncFfmpegUpload(http)
        self.watermark = AsyncFfmpegWatermark(http)


class AsyncNsVideoGrok:
    def __init__(self, http: AsyncHttp) -> None:
        self.grok_imagine_video = AsyncGrokGrokImagineVideo(http)
        self.grok_imagine_video_1_5_preview = AsyncGrokGrokImagineVideo15Preview(http)
        self.grok_video_1_5_max = AsyncGrokGrokVideo15Max(http)
        self.grok_video_1_5_pro = AsyncGrokGrokVideo15Pro(http)
        self.grok_video_3_max = AsyncGrokGrokVideo3Max(http)
        self.grok_video_3_pro = AsyncGrokGrokVideo3Pro(http)


class AsyncNsVideoHappywan:
    def __init__(self, http: AsyncHttp) -> None:
        self.image_to_video = AsyncHappywanImageToVideo(http)
        self.reference_to_video = AsyncHappywanReferenceToVideo(http)
        self.text_to_video = AsyncHappywanTextToVideo(http)


class AsyncNsVideoHunyuan:
    def __init__(self, http: AsyncHttp) -> None:
        self.image_to_video = AsyncHunyuanImageToVideo(http)
        self.text_to_video = AsyncHunyuanTextToVideo(http)


class AsyncNsVideoKling:
    def __init__(self, http: AsyncHttp) -> None:
        self.image_to_video = AsyncKlingImageToVideo(http)
        self.reference_to_video = AsyncKlingReferenceToVideo(http)
        self.text_to_video = AsyncKlingTextToVideo(http)


class AsyncNsVideoMingmou:
    def __init__(self, http: AsyncHttp) -> None:
        self.image_to_video = AsyncMingmouImageToVideo(http)
        self.text_to_video = AsyncMingmouTextToVideo(http)


class AsyncNsVideoMinimax:
    def __init__(self, http: AsyncHttp) -> None:
        self.cf = AsyncMinimaxCf(http)
        self.fl2v = AsyncMinimaxFl2v(http)
        self.lh_multi_reference = AsyncMinimaxLhMultiReference(http)
        self.multi_reference = AsyncMinimaxMultiReference(http)
        self.text_to_video = AsyncMinimaxTextToVideo(http)


class AsyncNsVideoPixverse:
    def __init__(self, http: AsyncHttp) -> None:
        self.image_to_video = AsyncPixverseImageToVideo(http)
        self.text_to_video = AsyncPixverseTextToVideo(http)


class AsyncNsVideoQwenVideo:
    def __init__(self, http: AsyncHttp) -> None:
        self.image_to_video = AsyncQwenVideoImageToVideo(http)
        self.reference_to_video = AsyncQwenVideoReferenceToVideo(http)
        self.text_to_video = AsyncQwenVideoTextToVideo(http)
        self.video_edit = AsyncQwenVideoVideoEdit(http)


class AsyncNsVideoSeedance2:
    def __init__(self, http: AsyncHttp) -> None:
        self.frames = AsyncSeedance2Frames(http)
        self.image_to_video = AsyncSeedance2ImageToVideo(http)
        self.seedance_1_0 = AsyncSeedance2Seedance10(http)
        self.text_to_video = AsyncSeedance2TextToVideo(http)


class AsyncNsVideoSora2:
    def __init__(self, http: AsyncHttp) -> None:
        self.image_to_video = AsyncSora2ImageToVideo(http)
        self.text_to_video = AsyncSora2TextToVideo(http)


class AsyncNsVideoVeo:
    def __init__(self, http: AsyncHttp) -> None:
        self.fast = AsyncVeoFast(http)
        self.frames = AsyncVeoFrames(http)
        self.image_to_video = AsyncVeoImageToVideo(http)
        self.text_to_video = AsyncVeoTextToVideo(http)


class AsyncNsVideoVidu:
    def __init__(self, http: AsyncHttp) -> None:
        self.image_to_video = AsyncViduImageToVideo(http)
        self.reference_to_video = AsyncViduReferenceToVideo(http)
        self.text_to_video = AsyncViduTextToVideo(http)


class AsyncNsVideoViralClone:
    def __init__(self, http: AsyncHttp) -> None:
        self.motion = AsyncViralCloneMotion(http)
        self.script = AsyncViralCloneScript(http)


class AsyncNsVideoVpro:
    def __init__(self, http: AsyncHttp) -> None:
        self.image_to_video = AsyncVproImageToVideo(http)
        self.reference_to_video = AsyncVproReferenceToVideo(http)
        self.text_to_video = AsyncVproTextToVideo(http)


class AsyncNsVideo:
    def __init__(self, http: AsyncHttp) -> None:
        self.grok = AsyncNsVideoGrok(http)
        self.happywan = AsyncNsVideoHappywan(http)
        self.hunyuan = AsyncNsVideoHunyuan(http)
        self.kling = AsyncNsVideoKling(http)
        self.mingmou = AsyncNsVideoMingmou(http)
        self.minimax = AsyncNsVideoMinimax(http)
        self.pixverse = AsyncNsVideoPixverse(http)
        self.qwen_video = AsyncNsVideoQwenVideo(http)
        self.seedance2 = AsyncNsVideoSeedance2(http)
        self.sora2 = AsyncNsVideoSora2(http)
        self.veo = AsyncNsVideoVeo(http)
        self.vidu = AsyncNsVideoVidu(http)
        self.viral_clone = AsyncNsVideoViralClone(http)
        self.vpro = AsyncNsVideoVpro(http)


class AsyncNsImageHunyuanImage:
    def __init__(self, http: AsyncHttp) -> None:
        self._3d = AsyncHunyuanImage3d(http)
        self.image_to_image = AsyncHunyuanImageImageToImage(http)
        self.panorama = AsyncHunyuanImagePanorama(http)
        self.text_to_image = AsyncHunyuanImageTextToImage(http)


class AsyncNsImageKlingImage:
    def __init__(self, http: AsyncHttp) -> None:
        self.image_to_image = AsyncKlingImageImageToImage(http)
        self.text_to_image = AsyncKlingImageTextToImage(http)


class AsyncNsImageMingmouImage:
    def __init__(self, http: AsyncHttp) -> None:
        self.text_to_image = AsyncMingmouImageTextToImage(http)


class AsyncNsImageMj:
    def __init__(self, http: AsyncHttp) -> None:
        self.text_to_image = AsyncMjTextToImage(http)


class AsyncNsImageNano:
    def __init__(self, http: AsyncHttp) -> None:
        self.image_to_image = AsyncNanoImageToImage(http)
        self.sync_call = AsyncNanoSyncCall(http)
        self.sync_call_multipart = AsyncNanoSyncCallMultipart(http)
        self.text_to_image = AsyncNanoTextToImage(http)


class AsyncNsImageQwen:
    def __init__(self, http: AsyncHttp) -> None:
        self.image_edit = AsyncQwenImageEdit(http)
        self.text_to_image = AsyncQwenTextToImage(http)


class AsyncNsImageSeedream:
    def __init__(self, http: AsyncHttp) -> None:
        self.image_to_image = AsyncSeedreamImageToImage(http)
        self.text_to_image = AsyncSeedreamTextToImage(http)


class AsyncNsImageGptImage:
    def __init__(self, http: AsyncHttp) -> None:
        self.image_to_image = AsyncSoraImageToImage(http)
        self.sync_call = AsyncSoraSyncCall(http)
        self.sync_call_edits = AsyncSoraSyncCallEdits(http)
        self.sync_call_variations = AsyncSoraSyncCallVariations(http)
        self.text_to_image = AsyncSoraTextToImage(http)


class AsyncNsImageViduImage:
    def __init__(self, http: AsyncHttp) -> None:
        self.image_to_image = AsyncViduImageImageToImage(http)
        self.text_to_image = AsyncViduImageTextToImage(http)


class AsyncNsImage:
    def __init__(self, http: AsyncHttp) -> None:
        self.hunyuan_image = AsyncNsImageHunyuanImage(http)
        self.kling_image = AsyncNsImageKlingImage(http)
        self.mingmou_image = AsyncNsImageMingmouImage(http)
        self.mj = AsyncNsImageMj(http)
        self.nano = AsyncNsImageNano(http)
        self.qwen = AsyncNsImageQwen(http)
        self.seedream = AsyncNsImageSeedream(http)
        self.gpt_image = AsyncNsImageGptImage(http)
        self.vidu_image = AsyncNsImageViduImage(http)


class AsyncNsAsrQwenAsr:
    def __init__(self, http: AsyncHttp) -> None:
        self.fast_recognition = AsyncQwenAsrFastRecognition(http)
        self.file_transcription = AsyncQwenAsrFileTranscription(http)


class AsyncNsAsr:
    def __init__(self, http: AsyncHttp) -> None:
        self.qwen_asr = AsyncNsAsrQwenAsr(http)


class AsyncNsTts:
    def __init__(self, http: AsyncHttp) -> None:
        self.synthesize = AsyncTtsSynthesize(http)


class AsyncCapabilityNamespaces:
    """``client.image`` / ``video`` / ``music`` / ``asr`` / ``ffmpeg`` / ``tts``, generated from the spec."""

    music: AsyncNsMusic
    ffmpeg: AsyncNsFfmpeg
    video: AsyncNsVideo
    image: AsyncNsImage
    asr: AsyncNsAsr
    tts: AsyncNsTts

    def _init_namespaces(self, http: AsyncHttp) -> None:
        self.music = AsyncNsMusic(http)
        self.ffmpeg = AsyncNsFfmpeg(http)
        self.video = AsyncNsVideo(http)
        self.image = AsyncNsImage(http)
        self.asr = AsyncNsAsr(http)
        self.tts = AsyncNsTts(http)


