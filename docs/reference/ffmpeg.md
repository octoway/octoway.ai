<!-- GENERATED FILE — do not edit by hand. Regenerate with `node scripts/gen/index.mjs docs`. -->
# FFmpeg media processing

19 capabilities. Every method is available in the Node, Python and Java SDKs with the same name (`camelCase` in Node and Java, `snake_case` in Python). Asynchronous capabilities also have `submit` (returns a task) next to `run`. See [Tasks](../tasks.md) for how waiting works.

### FFmpeg — Burn Subtitle

`POST /v1/ffmpeg/burn_subtitle` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.ffmpeg.burnSubtitle.run({ ... })` |
| Python | `client.ffmpeg.burn_subtitle.run(...)` |
| Java | `client.ffmpeg().burnSubtitle().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `inputUrl` | string | yes | Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN |
| `subtitleUrl` | string | yes | Subtitle file URL (trusted allowlist domain); recognizes .srt / .ass / .vtt, other extensions treated as .srt |
| `mode` | string | no | Mode: soft (mov_text switchable track, no re-encode, mp4 output) / hard (burned into pixels, video re-encoded, audio copied), default soft |
| `webhookUrl` | string | no | Completion webhook URL (optional) |

### FFmpeg — Compress

`POST /v1/ffmpeg/compress` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.ffmpeg.compress.run({ ... })` |
| Python | `client.ffmpeg.compress.run(...)` |
| Java | `client.ffmpeg().compress().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `inputUrl` | string | yes | Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN |
| `crf` | integer | no | Quality [18,32], higher = smaller, default 26 |
| `targetBitrate` | string | no | Target bitrate [100k,8000k]; alternative to crf |
| `webhookUrl` | string | no | Completion webhook URL (optional) |

### FFmpeg — Concat

`POST /v1/ffmpeg/concat` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.ffmpeg.concat.run({ ... })` |
| Python | `client.ffmpeg.concat.run(...)` |
| Java | `client.ffmpeg().concat().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `inputUrls` | string[] | yes | Video URL array, 2-200; order is the concat order; mismatched codec/resolution is auto re-encoded to align |
| `webhookUrl` | string | no | Completion webhook URL (optional) |

### FFmpeg — Concat with Transitions

`POST /v1/ffmpeg/concat_transition` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.ffmpeg.concatTransition.run({ ... })` |
| Python | `client.ffmpeg.concat_transition.run(...)` |
| Java | `client.ffmpeg().concatTransition().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `inputUrls` | string[] | yes | Video URL array, 2-500, in play order |
| `transitions` | object[] | yes | Per-seam transitions, length exactly inputUrls − 1; each { index: 0..N-2 ascending, kind: none / crossfade / dip, durationMs: ms (0 for none) }. crossfade shortens total length via overlap; dip is dip-to-black and keeps total length |
| `headFadeInMs` | integer | no | Head fade-in from black (ms), default 0; does not change total length |
| `tailFadeOutMs` | integer | no | Tail fade-out to black (ms), default 0; does not change total length |
| `webhookUrl` | string | no | Completion webhook URL (optional) |

### FFmpeg — Extract Audio

`POST /v1/ffmpeg/extract_audio` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.ffmpeg.extractAudio.run({ ... })` |
| Python | `client.ffmpeg.extract_audio.run(...)` |
| Java | `client.ffmpeg().extractAudio().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `inputUrl` | string | yes | Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN |
| `format` | string | no | Audio format: mp3 / aac / wav, default mp3 |
| `webhookUrl` | string | no | Completion webhook URL (optional) |

### FFmpeg — Extract Single Frame

`POST /v1/ffmpeg/extract_frame` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.ffmpeg.extractFrame.run({ ... })` |
| Python | `client.ffmpeg.extract_frame.run(...)` |
| Java | `client.ffmpeg().extractFrame().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `inputUrl` | string | yes | Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN |
| `position` | string \| number | no | "last" for the last frame (default), or a number of seconds for that moment; a value past the duration falls back to the last frame |
| `format` | string | no | Image format: png (default) / jpg |
| `webhookUrl` | string | no | Completion webhook URL (optional) |

### FFmpeg — Extract Frames

`POST /v1/ffmpeg/frames` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.ffmpeg.frames.run({ ... })` |
| Python | `client.ffmpeg.frames.run(...)` |
| Java | `client.ffmpeg().frames().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `inputUrl` | string | yes | Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN |
| `interval` | number | no | Interval (sec) [0.5,60], default 1; or use fps |
| `fps` | number | no | Frames per sec [0.1,5]; or use interval |
| `format` | string | no | Image format: jpg / png, default jpg |
| `webhookUrl` | string | no | Completion webhook URL (optional) |

### FFmpeg — Mux Audio

`POST /v1/ffmpeg/mux` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.ffmpeg.mux.run({ ... })` |
| Python | `client.ffmpeg.mux.run(...)` |
| Java | `client.ffmpeg().mux().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `inputUrl` | string | yes | Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN |
| `audioUrl` | string | yes | Audio URL (allowlist domain) |
| `mode` | string | no | replace / add audio track, default replace |
| `webhookUrl` | string | no | Completion webhook URL (optional) |

### FFmpeg — Timeline Audio Mux

`POST /v1/ffmpeg/mux_timeline` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.ffmpeg.muxTimeline.run({ ... })` |
| Python | `client.ffmpeg.mux_timeline.run(...)` |
| Java | `client.ffmpeg().muxTimeline().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `inputUrl` | string | yes | Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN |
| `audioUrls` | string[] | yes | Audio URL array, 1-100, all on allowlist domains |
| `offsets` | number[] | yes | Start offset (sec) per audio; length must equal audioUrls, non-negative and non-decreasing |
| `mode` | string | no | replace drops the original track (default) / add mixes with it (auto-falls back to replace when the video has no audio track) |
| `keepVideoLength` | boolean | no | Whether output equals the video length: true (default) pads silence if short, trims if long; false leaves it unconstrained |
| `webhookUrl` | string | no | Completion webhook URL (optional) |

### FFmpeg — Character Nameplate

`POST /v1/ffmpeg/overlay_text` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.ffmpeg.overlayText.run({ ... })` |
| Python | `client.ffmpeg.overlay_text.run(...)` |
| Java | `client.ffmpeg().overlayText().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `inputUrl` | string | yes | Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN |
| `overlays` | object[] | yes | Nameplate array, 1-4 items; each { style: style name (currently only nameplate), startMs: appearance time in ms (>=0), durationMs: display length in ms (>0), slot: vertical slot 0-3 (default 0, no duplicates within one request), title: character name (required, single line <=64 chars), subtitle: role subtitle (optional, single line <=64 chars), align: horizontal alignment (optional, left / right / center, default left; title and subtitle align together, right uses the same margin as left) }. A window past the video end is clamped to the tail; an item starting after the end is silently dropped |
| `webhookUrl` | string | no | Completion webhook URL (optional) |

### FFmpeg — Media Probe

`POST /v1/ffmpeg/probe` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.ffmpeg.probe.run({ ... })` |
| Python | `client.ffmpeg.probe.run(...)` |
| Java | `client.ffmpeg().probe().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `inputUrl` | string | yes | Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN |

### FFmpeg — Deep QC

`POST /v1/ffmpeg/qc` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.ffmpeg.qc.run({ ... })` |
| Python | `client.ffmpeg.qc.run(...)` |
| Java | `client.ffmpeg().qc().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `inputUrl` | string | yes | Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN |
| `webhookUrl` | string | no | Completion webhook URL (optional) |

### FFmpeg — Scale

`POST /v1/ffmpeg/scale` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.ffmpeg.scale.run({ ... })` |
| Python | `client.ffmpeg.scale.run(...)` |
| Java | `client.ffmpeg().scale().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `inputUrl` | string | yes | Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN |
| `resolution` | string | yes | Target: 480p / 720p / 1080p |
| `webhookUrl` | string | no | Completion webhook URL (optional) |

### FFmpeg — Thumbnail

`POST /v1/ffmpeg/thumbnail` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.ffmpeg.thumbnail.run({ ... })` |
| Python | `client.ffmpeg.thumbnail.run(...)` |
| Java | `client.ffmpeg().thumbnail().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `inputUrl` | string | yes | Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN |
| `time` | number | no | Capture time (sec, >=0), default 0 |
| `format` | string | no | Image format: jpg / png, default jpg |
| `webhookUrl` | string | no | Completion webhook URL (optional) |

### FFmpeg — Video to GIF

`POST /v1/ffmpeg/to_gif` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.ffmpeg.toGif.run({ ... })` |
| Python | `client.ffmpeg.to_gif.run(...)` |
| Java | `client.ffmpeg().toGif().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `inputUrl` | string | yes | Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN |
| `fps` | integer | no | FPS [5,25], default 12 |
| `width` | integer | no | Width px [160,720], aspect-kept, default 480 |
| `start` | number | no | Start sec, default 0 |
| `duration` | number | no | Clip length (sec), default full length |
| `webhookUrl` | string | no | Completion webhook URL (optional) |

### FFmpeg — Transcode

`POST /v1/ffmpeg/transcode` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.ffmpeg.transcode.run({ ... })` |
| Python | `client.ffmpeg.transcode.run(...)` |
| Java | `client.ffmpeg().transcode().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `inputUrl` | string | yes | Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN |
| `format` | string | no | Container: mp4 / webm / mkv, default mp4 |
| `vcodec` | string | no | Video codec: h264 / h265 / vp9, default h264 |
| `acodec` | string | no | Audio codec: aac / opus / copy, default aac |
| `webhookUrl` | string | no | Completion webhook URL (optional) |

### FFmpeg — Trim

`POST /v1/ffmpeg/trim` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.ffmpeg.trim.run({ ... })` |
| Python | `client.ffmpeg.trim.run(...)` |
| Java | `client.ffmpeg().trim().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `inputUrl` | string | yes | Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN |
| `start` | number | yes | Start time (sec, >=0) |
| `end` | number | yes | End time (sec, >start) |
| `webhookUrl` | string | no | Completion webhook URL (optional) |

### FFmpeg — Upload File

`POST /v1/ffmpeg/upload` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.ffmpeg.upload.run({ ... })` |
| Python | `client.ffmpeg.upload.run(...)` |
| Java | `client.ffmpeg().upload().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `file` | file | yes | Media file, <=200MB (multipart form field) |

### FFmpeg — Watermark

`POST /v1/ffmpeg/watermark` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.ffmpeg.watermark.run({ ... })` |
| Python | `client.ffmpeg.watermark.run(...)` |
| Java | `client.ffmpeg().watermark().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `inputUrl` | string | yes | Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN |
| `imageUrl` | string | yes | Watermark image URL (allowlist domain) |
| `position` | string | no | Position: tl / tr / bl / br / center, default br |
| `opacity` | number | no | Opacity [0,1], default 1.0 |
| `margin` | integer | no | Margin px [0,200], default 10 |
| `webhookUrl` | string | no | Completion webhook URL (optional) |

