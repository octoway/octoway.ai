<!-- GENERATED FILE — do not edit by hand. Regenerate with `node scripts/gen/index.mjs docs`. -->
# Video generation

45 capabilities. Every method is available in the Node, Python and Java SDKs with the same name (`camelCase` in Node and Java, `snake_case` in Python). Asynchronous capabilities also have `submit` (returns a task) next to `run`. See [Tasks](../tasks.md) for how waiting works.

## grok

### Grok Video — grok-imagine-video

`POST /api/octoway/generator/grok` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.grok.grokImagineVideo.run({ ... })` |
| Python | `client.video.grok.grok_imagine_video.run(...)` |
| Java | `client.video().grok().grokImagineVideo().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Fixed: grok-imagine-video |
| `prompt` | string | no | Video description |
| `imageUrls` | string[] | no | Image-to-video reference image(s), multiple supported (optional). |
| `duration` | integer | no | Duration (sec), custom >=1, default 6; directly affects billing. |
| `resolution` | string | no | 480p / 720p only (invalid falls back to 480p), default 480p. |
| `aspectRatio` | string | no | Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9 |
| `mode` | string | no | fun / normal / spicy (invalid ignored) |
| `nsfwChecker` | boolean | no | Enable NSFW check, default false |
| `callBackUrl` | string | no | Completion callback URL |

### Grok Video — grok-imagine-video-1.5-preview

`POST /api/octoway/generator/grok` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.grok.grokImagineVideo15Preview.run({ ... })` |
| Python | `client.video.grok.grok_imagine_video_1_5_preview.run(...)` |
| Java | `client.video().grok().grokImagineVideo15Preview().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Fixed: grok-imagine-video-1.5-preview |
| `prompt` | string | no | Video description |
| `imageUrls` | string[] | no | Image-to-video reference image, single only (optional). |
| `duration` | integer | no | Duration (sec), custom >=1, default 6; directly affects billing. |
| `resolution` | string | no | 480p / 720p only (invalid falls back to 480p), default 480p. |
| `aspectRatio` | string | no | Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9 |
| `mode` | string | no | fun / normal / spicy (invalid ignored) |
| `nsfwChecker` | boolean | no | Enable NSFW check, default false |
| `callBackUrl` | string | no | Completion callback URL |

### Grok Video — grok-video-1.5-max

`POST /api/octoway/generator/grok` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.grok.grokVideo15Max.run({ ... })` |
| Python | `client.video.grok.grok_video_1_5_max.run(...)` |
| Java | `client.video().grok().grokVideo15Max().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Fixed: grok-video-1.5-max |
| `prompt` | string | no | Video description |
| `imageUrls` | string[] | no | First-frame reference image for image-to-video (optional). |
| `duration` | integer | no | Duration (sec), custom >=1, default 6; directly affects billing. |
| `resolution` | string | no | 480p / 540p / 720p / 1080p, default 480p. |
| `aspectRatio` | string | no | Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9 |
| `mode` | string | no | fun / normal / spicy (invalid ignored) |
| `nsfwChecker` | boolean | no | Enable NSFW check, default false |
| `callBackUrl` | string | no | Completion callback URL |

### Grok Video — grok-video-1.5-pro

`POST /api/octoway/generator/grok` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.grok.grokVideo15Pro.run({ ... })` |
| Python | `client.video.grok.grok_video_1_5_pro.run(...)` |
| Java | `client.video().grok().grokVideo15Pro().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Fixed: grok-video-1.5-pro |
| `prompt` | string | no | Video description |
| `imageUrls` | string[] | no | First-frame reference image for image-to-video (optional). |
| `duration` | integer | no | Duration (sec), custom >=1, default 6; directly affects billing. |
| `resolution` | string | no | 480p / 540p / 720p / 1080p, default 480p. |
| `aspectRatio` | string | no | Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9 |
| `mode` | string | no | fun / normal / spicy (invalid ignored) |
| `nsfwChecker` | boolean | no | Enable NSFW check, default false |
| `callBackUrl` | string | no | Completion callback URL |

### Grok Video — grok-video-3-max

`POST /api/octoway/generator/grok` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.grok.grokVideo3Max.run({ ... })` |
| Python | `client.video.grok.grok_video_3_max.run(...)` |
| Java | `client.video().grok().grokVideo3Max().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Fixed: grok-video-3-max |
| `prompt` | string | no | Video description |
| `imageUrls` | string[] | no | Optional first-frame reference image. |
| `duration` | integer | no | Fixed 15s (input ignored). |
| `resolution` | string | no | 480p / 540p / 720p / 1080p, default 480p. |
| `aspectRatio` | string | no | Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9 |
| `mode` | string | no | fun / normal / spicy (invalid ignored) |
| `nsfwChecker` | boolean | no | Enable NSFW check, default false |
| `callBackUrl` | string | no | Completion callback URL |

### Grok Video — grok-video-3-pro

`POST /api/octoway/generator/grok` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.grok.grokVideo3Pro.run({ ... })` |
| Python | `client.video.grok.grok_video_3_pro.run(...)` |
| Java | `client.video().grok().grokVideo3Pro().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Fixed: grok-video-3-pro |
| `prompt` | string | no | Video description |
| `imageUrls` | string[] | no | Optional first-frame reference image. |
| `duration` | integer | no | Fixed 10s (input ignored). |
| `resolution` | string | no | 480p / 540p / 720p / 1080p, default 480p. |
| `aspectRatio` | string | no | Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9 |
| `mode` | string | no | fun / normal / spicy (invalid ignored) |
| `nsfwChecker` | boolean | no | Enable NSFW check, default false |
| `callBackUrl` | string | no | Completion callback URL |

## happywan

### HappyWan Video — Image / First-Last Frame Video

`POST /api/octoway/generator/happywan` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.happywan.imageToVideo.run({ ... })` |
| Python | `client.video.happywan.image_to_video.run(...)` |
| Java | `client.video().happywan().imageToVideo().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Sub-model: happywan-1.0 / happywan-1.0-prime (see the sub-model table below) |
| `prompt` | string | no | Video description (optional; materials can drive generation) |
| `firstFrameUrl` | string | yes | First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls |
| `lastFrameUrl` | string | no | Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition) |
| `negativePrompt` | string | no | Negative prompt (optional) |
| `duration` | integer | no | Duration (sec), range depends on the sub-model (see table), default 5 |
| `resolution` | string | no | 480P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled |
| `generateAudio` | boolean | no | Whether to generate audio (optional; only happywan-1.0 / happywan-1.0-prime; omitted = the model's default behaviour; same price with or without audio) |
| `enhancePrompt` | boolean | no | Whether to auto-enhance the prompt (optional) |
| `seed` | integer | no | Random seed (optional) |
| `returnFirstFrame` | boolean | no | Also return the first / last / given-second frame image of the result video (optional) |
| `returnLastFrame` | boolean | no | Also return the first / last / given-second frame image of the result video (optional) |
| `returnFrameAtSecond` | number | no | Also return the first / last / given-second frame image of the result video (optional) |

### HappyWan Video — Reference to Video

`POST /api/octoway/generator/happywan` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.happywan.referenceToVideo.run({ ... })` |
| Python | `client.video.happywan.reference_to_video.run(...)` |
| Java | `client.video().happywan().referenceToVideo().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Sub-model: happywan-1.0 / happywan-1.0-prime (see the sub-model table below) |
| `prompt` | string | no | Video description (optional; materials can drive generation) |
| `imageUrls` | any[] | no | Reference image URL array (≤50, publicly reachable); send at least one of imageUrls / videoUrls |
| `videoUrls` | any[] | no | Reference video URL (≤10; only happywan-1.0 / happywan-1.0-prime; billed at the "with reference video" tier) |
| `audioUrls` | any[] | no | Reference audio URL array (≤10, publicly reachable); must be sent together with imageUrls / videoUrls, audio alone cannot drive a video |
| `negativePrompt` | string | no | Negative prompt (optional) |
| `duration` | integer | no | Duration (sec), range depends on the sub-model (see table), default 5 |
| `resolution` | string | no | 480P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled |
| `aspectRatio` | string | no | Aspect ratio: 21:9 / 16:9 / 9:16 / 3:2 / 2:3 / 3:4 / 4:3 / 1:1 / adaptive (adaptive = the model picks the frame) |
| `generateAudio` | boolean | no | Whether to generate audio (optional; only happywan-1.0 / happywan-1.0-prime; omitted = the model's default behaviour; same price with or without audio) |
| `enhancePrompt` | boolean | no | Whether to auto-enhance the prompt (optional) |
| `seed` | integer | no | Random seed (optional) |
| `returnFirstFrame` | boolean | no | Also return the first / last / given-second frame image of the result video (optional) |
| `returnLastFrame` | boolean | no | Also return the first / last / given-second frame image of the result video (optional) |
| `returnFrameAtSecond` | number | no | Also return the first / last / given-second frame image of the result video (optional) |

### HappyWan Video — Text to Video

`POST /api/octoway/generator/happywan` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.happywan.textToVideo.run({ ... })` |
| Python | `client.video.happywan.text_to_video.run(...)` |
| Java | `client.video().happywan().textToVideo().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Sub-model: happywan-1.0 / happywan-1.0-prime (see the sub-model table below) |
| `prompt` | string | yes | Video description (required for text-to-video) |
| `negativePrompt` | string | no | Negative prompt (optional) |
| `duration` | integer | no | Duration (sec), range depends on the sub-model (see table), default 5 |
| `resolution` | string | no | 480P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled |
| `aspectRatio` | string | no | Aspect ratio: 21:9 / 16:9 / 9:16 / 3:2 / 2:3 / 3:4 / 4:3 / 1:1 / adaptive (adaptive = the model picks the frame) |
| `generateAudio` | boolean | no | Whether to generate audio (optional; only happywan-1.0 / happywan-1.0-prime; omitted = the model's default behaviour; same price with or without audio) |
| `enhancePrompt` | boolean | no | Whether to auto-enhance the prompt (optional) |
| `seed` | integer | no | Random seed (optional) |
| `returnFirstFrame` | boolean | no | Also return the first / last / given-second frame image of the result video (optional) |
| `returnLastFrame` | boolean | no | Also return the first / last / given-second frame image of the result video (optional) |
| `returnFrameAtSecond` | number | no | Also return the first / last / given-second frame image of the result video (optional) |

## hunyuan

### Tencent HunyuanVideo — Image / First-Last Frame Video

`POST /api/octoway/generator/hunyuan` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.hunyuan.imageToVideo.run({ ... })` |
| Python | `client.video.hunyuan.image_to_video.run(...)` |
| Java | `client.video().hunyuan().imageToVideo().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Sub-model: hunyuan-video-1.5 (see the sub-model table below) |
| `prompt` | string | no | Video description (optional; materials can drive generation) |
| `firstFrameUrl` | string | yes | First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls |
| `lastFrameUrl` | string | no | Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition) |
| `negativePrompt` | string | no | Negative prompt (optional) |
| `duration` | integer | no | Duration (sec), range depends on the sub-model (see table), default 5 |
| `resolution` | string | no | 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled |
| `enhancePrompt` | boolean | no | Whether to auto-enhance the prompt (optional) |
| `seed` | integer | no | Random seed (optional) |
| `returnFirstFrame` | boolean | no | Also return the first / last / given-second frame image of the result video (optional) |
| `returnLastFrame` | boolean | no | Also return the first / last / given-second frame image of the result video (optional) |
| `returnFrameAtSecond` | number | no | Also return the first / last / given-second frame image of the result video (optional) |

### Tencent HunyuanVideo — Text to Video

`POST /api/octoway/generator/hunyuan` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.hunyuan.textToVideo.run({ ... })` |
| Python | `client.video.hunyuan.text_to_video.run(...)` |
| Java | `client.video().hunyuan().textToVideo().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Sub-model: hunyuan-video-1.5 (see the sub-model table below) |
| `prompt` | string | yes | Video description (required for text-to-video) |
| `negativePrompt` | string | no | Negative prompt (optional) |
| `duration` | integer | no | Duration (sec), range depends on the sub-model (see table), default 5 |
| `resolution` | string | no | 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled |
| `aspectRatio` | string | no | Aspect ratio, e.g. 16:9 / 9:16 / 1:1 |
| `enhancePrompt` | boolean | no | Whether to auto-enhance the prompt (optional) |
| `seed` | integer | no | Random seed (optional) |
| `returnFirstFrame` | boolean | no | Also return the first / last / given-second frame image of the result video (optional) |
| `returnLastFrame` | boolean | no | Also return the first / last / given-second frame image of the result video (optional) |
| `returnFrameAtSecond` | number | no | Also return the first / last / given-second frame image of the result video (optional) |

## kling

### Kling — Image / First-Last Frame Video

`POST /api/octoway/generator/kling` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.kling.imageToVideo.run({ ... })` |
| Python | `client.video.kling.image_to_video.run(...)` |
| Java | `client.video().kling().imageToVideo().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Sub-model: kling-3.0-turbo / kling-3.0-omni / kling-3.0 / kling-o1 / kling-2.6 / kling-2.5-turbo / kling-2.1 / kling-2.0 / kling-1.6 (see the sub-model table below) |
| `prompt` | string | no | Video description (optional; materials can drive generation) |
| `firstFrameUrl` | string | yes | First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls |
| `lastFrameUrl` | string | no | Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition) |
| `negativePrompt` | string | no | Negative prompt (optional) |
| `duration` | integer | no | Duration (sec), range depends on the sub-model (see table), default 5 |
| `resolution` | string | no | 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled |
| `generateAudio` | boolean | no | Whether to generate audio, default false (only kling-3.0-omni / kling-3.0 / kling-2.6; billed at the audio tier) |
| `enhancePrompt` | boolean | no | Whether to auto-enhance the prompt (optional) |
| `seed` | integer | no | Random seed (optional) |
| `returnFirstFrame` | boolean | no | Also return the first / last / given-second frame image of the result video (optional) |
| `returnLastFrame` | boolean | no | Also return the first / last / given-second frame image of the result video (optional) |
| `returnFrameAtSecond` | number | no | Also return the first / last / given-second frame image of the result video (optional) |

### Kling — Reference to Video

`POST /api/octoway/generator/kling` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.kling.referenceToVideo.run({ ... })` |
| Python | `client.video.kling.reference_to_video.run(...)` |
| Java | `client.video().kling().referenceToVideo().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Sub-model: kling-3.0-turbo / kling-3.0-omni / kling-3.0 / kling-o1 / kling-2.6 / kling-2.5-turbo / kling-2.1 / kling-2.0 / kling-1.6 (see the sub-model table below) |
| `prompt` | string | no | Video description (optional; materials can drive generation) |
| `imageUrls` | any[] | no | Reference image URL array (≤7, publicly reachable); send at least one of imageUrls / videoUrls |
| `videoUrls` | any[] | no | Reference video URL (≤1; only kling-3.0-omni / kling-o1; billed at the "with reference video" tier and cannot be combined with audio) |
| `negativePrompt` | string | no | Negative prompt (optional) |
| `duration` | integer | no | Duration (sec), range depends on the sub-model (see table), default 5 |
| `resolution` | string | no | 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled |
| `aspectRatio` | string | no | Aspect ratio, e.g. 16:9 / 9:16 / 1:1 |
| `generateAudio` | boolean | no | Whether to generate audio, default false (only kling-3.0-omni / kling-3.0 / kling-2.6; billed at the audio tier) |
| `enhancePrompt` | boolean | no | Whether to auto-enhance the prompt (optional) |
| `seed` | integer | no | Random seed (optional) |
| `returnFirstFrame` | boolean | no | Also return the first / last / given-second frame image of the result video (optional) |
| `returnLastFrame` | boolean | no | Also return the first / last / given-second frame image of the result video (optional) |
| `returnFrameAtSecond` | number | no | Also return the first / last / given-second frame image of the result video (optional) |

### Kling — Text to Video

`POST /api/octoway/generator/kling` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.kling.textToVideo.run({ ... })` |
| Python | `client.video.kling.text_to_video.run(...)` |
| Java | `client.video().kling().textToVideo().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Sub-model: kling-3.0-turbo / kling-3.0-omni / kling-3.0 / kling-o1 / kling-2.6 / kling-2.5-turbo / kling-2.1 / kling-2.0 / kling-1.6 (see the sub-model table below) |
| `prompt` | string | yes | Video description (required for text-to-video) |
| `negativePrompt` | string | no | Negative prompt (optional) |
| `duration` | integer | no | Duration (sec), range depends on the sub-model (see table), default 5 |
| `resolution` | string | no | 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled |
| `aspectRatio` | string | no | Aspect ratio, e.g. 16:9 / 9:16 / 1:1 |
| `generateAudio` | boolean | no | Whether to generate audio, default false (only kling-3.0-omni / kling-3.0 / kling-2.6; billed at the audio tier) |
| `enhancePrompt` | boolean | no | Whether to auto-enhance the prompt (optional) |
| `seed` | integer | no | Random seed (optional) |
| `returnFirstFrame` | boolean | no | Also return the first / last / given-second frame image of the result video (optional) |
| `returnLastFrame` | boolean | no | Also return the first / last / given-second frame image of the result video (optional) |
| `returnFrameAtSecond` | number | no | Also return the first / last / given-second frame image of the result video (optional) |

## mingmou

### Tencent Mingmou — Image / First-Last Frame Video

`POST /api/octoway/generator/mingmou` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.mingmou.imageToVideo.run({ ... })` |
| Python | `client.video.mingmou.image_to_video.run(...)` |
| Java | `client.video().mingmou().imageToVideo().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Sub-model: mingmou-1.0 (see the sub-model table below) |
| `prompt` | string | no | Video description (optional; materials can drive generation) |
| `firstFrameUrl` | string | yes | First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls |
| `lastFrameUrl` | string | no | Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition) |
| `negativePrompt` | string | no | Negative prompt (optional) |
| `duration` | integer | no | Duration (sec), range depends on the sub-model (see table), default 5 |
| `resolution` | string | no | 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled |
| `enhancePrompt` | boolean | no | Whether to auto-enhance the prompt (optional) |
| `seed` | integer | no | Random seed (optional) |
| `returnFirstFrame` | boolean | no | Also return the first / last / given-second frame image of the result video (optional) |
| `returnLastFrame` | boolean | no | Also return the first / last / given-second frame image of the result video (optional) |
| `returnFrameAtSecond` | number | no | Also return the first / last / given-second frame image of the result video (optional) |

### Tencent Mingmou — Text to Video

`POST /api/octoway/generator/mingmou` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.mingmou.textToVideo.run({ ... })` |
| Python | `client.video.mingmou.text_to_video.run(...)` |
| Java | `client.video().mingmou().textToVideo().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Sub-model: mingmou-1.0 (see the sub-model table below) |
| `prompt` | string | yes | Video description (required for text-to-video) |
| `negativePrompt` | string | no | Negative prompt (optional) |
| `duration` | integer | no | Duration (sec), range depends on the sub-model (see table), default 5 |
| `resolution` | string | no | 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled |
| `aspectRatio` | string | no | Aspect ratio, e.g. 16:9 / 9:16 / 1:1 |
| `enhancePrompt` | boolean | no | Whether to auto-enhance the prompt (optional) |
| `seed` | integer | no | Random seed (optional) |
| `returnFirstFrame` | boolean | no | Also return the first / last / given-second frame image of the result video (optional) |
| `returnLastFrame` | boolean | no | Also return the first / last / given-second frame image of the result video (optional) |
| `returnFrameAtSecond` | number | no | Also return the first / last / given-second frame image of the result video (optional) |

## minimax

### MiniMax — CF Super-res

`POST /v1/videos` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.minimax.cf.run({ ... })` |
| Python | `client.video.minimax.cf.run(...)` |
| Java | `client.video().minimax().cf().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | no | Fixed minimax-h3 |
| `workflow_id` | string | yes | Workflow; 1 of 3 on this page: cf-multi-reference / cf-mj / cf-fl2v. See the table below for what each does; none of these can be inferred from inputs — you must set it explicitly |
| `prompt` | string | yes | Required. Text description (the new engine always requires prompt — including image-to-video and first/last-frame, e.g. "gentle camera push-in, soft light") |
| `image_urls` | string[] | no | Reference image URLs, up to 9 (alias: images). Only for cf-multi-reference / cf-mj, where it is required; not accepted by cf-fl2v |
| `first_image` | string | no | First-frame keyframe image URL (alias: first_frame_image). Only for cf-fl2v, where it is required |
| `last_image` | string | no | Last-frame keyframe image URL (optional, alias: last_frame_image). Only for cf-fl2v; must accompany first_image — passing last only returns invalid_request |
| `ratio` | string | no | Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (ratio x resolution tier determine the output size; see the size table) |
| `resolution` | string | no | Resolution tier (CF super-res workflow): 2K / 4K, default 2K (480P/768P/1080P not accepted); priced above the standard tiers — see the pricing page |
| `duration` | integer | no | Duration (sec) integer 4-15, default 4 (alias: seconds); cf-fl2v caps at 10 seconds |
| `reference_videos` | string[] | no | Reference video URLs, up to 3, as motion/style reference (alias: reference_video). Only for cf-multi-reference / cf-mj |
| `audio_urls` | string[] | no | Audio URLs, up to 3, for audio-guided generation (alias: reference_audios). Only for cf-multi-reference / cf-mj |
| `prompt_enhance` | boolean | no | Prompt enhancement (optional, boolean); defaults to on if omitted |

### MiniMax — First/Last Frame Video

`POST /v1/videos` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.minimax.fl2v.run({ ... })` |
| Python | `client.video.minimax.fl2v.run(...)` |
| Java | `client.video().minimax().fl2v().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | no | Fixed minimax-h3 |
| `workflow_id` | string | no | Workflow; this page uses fl2v (omit to infer from inputs: first_image->fl2v, image_urls->multi-reference, none->text-to-video; CF super-res / 4-image / flexible-multi-ref / MJ cannot be inferred and must be set explicitly) |
| `prompt` | string | yes | Required. Text description (the new engine always requires prompt — including image-to-video and first/last-frame, e.g. "gentle camera push-in, soft light") |
| `first_image` | string | yes | First-frame keyframe image URL (required, alias: first_frame_image); first-only pins the opening frame, the model free-runs the ending |
| `last_image` | string | no | Last-frame keyframe image URL (optional, alias: last_frame_image); must accompany first_image — passing last only returns invalid_request |
| `ratio` | string | no | Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (ratio x resolution tier determine the output size; see the size table) |
| `resolution` | string | no | Resolution tier (case-insensitive): 480P / 768P / 1080P, default 1080P; the unit price varies by tier — see the pricing page |
| `duration` | integer | no | Duration (sec) integer 4~10, default 4 (alias: seconds) |
| `prompt_enhance` | boolean | no | Prompt enhancement (optional, boolean); defaults to on if omitted |

### MiniMax — Flexible Multi-reference

`POST /v1/videos` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.minimax.lhMultiReference.run({ ... })` |
| Python | `client.video.minimax.lh_multi_reference.run(...)` |
| Java | `client.video().minimax().lhMultiReference().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | no | Fixed minimax-h3 |
| `workflow_id` | string | no | Workflow; this page uses lh-multi-reference (omit to infer from inputs: first_image->fl2v, image_urls->multi-reference, none->text-to-video; CF super-res / 4-image / flexible-multi-ref / MJ cannot be inferred and must be set explicitly) |
| `prompt` | string | yes | Required. Text description (the new engine always requires prompt — including image-to-video and first/last-frame, e.g. "gentle camera push-in, soft light") |
| `image_urls` | string[] | yes | Reference image URLs, up to 4 (alias: images) |
| `ratio` | string | no | Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (ratio x resolution tier determine the output size; see the size table) |
| `resolution` | string | no | Resolution tier (case-insensitive): 480P / 768P, default 768P; the unit price varies by tier — see the pricing page |
| `duration` | integer | no | Duration (sec) integer 4~10, default 4 (alias: seconds) |
| `prompt_enhance` | boolean | no | Prompt enhancement (optional, boolean); defaults to on if omitted |

### MiniMax — Multi-image Reference

`POST /v1/videos` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.minimax.multiReference.run({ ... })` |
| Python | `client.video.minimax.multi_reference.run(...)` |
| Java | `client.video().minimax().multiReference().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | no | Fixed minimax-h3 |
| `workflow_id` | string | no | Workflow; 1 of 3 on this page: multi-reference / multi-reference-4 / mj. See the table below for what each does; omit it and inputs are inferred as multi-reference; the other values must be set explicitly |
| `prompt` | string | yes | Required. Text description (the new engine always requires prompt — including image-to-video and first/last-frame, e.g. "gentle camera push-in, soft light") |
| `image_urls` | string[] | yes | Reference image URLs, up to 9 (alias: images) |
| `ratio` | string | no | Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (ratio x resolution tier determine the output size; see the size table) |
| `resolution` | string | no | Resolution tier (case-insensitive): 480P / 768P / 1080P, default 1080P; the unit price varies by tier — see the pricing page |
| `duration` | integer | no | Duration (sec) integer 4~15, default 4 (alias: seconds) |
| `reference_videos` | string[] | no | Reference video URLs, up to 3, as motion/style reference (aliases: reference_video (single) / video_urls / videos) |
| `audio_urls` | string[] | no | Audio URLs, up to 3, for audio-guided generation (alias: reference_audios) |
| `prompt_enhance` | boolean | no | Prompt enhancement (optional, boolean); defaults to on if omitted |

### MiniMax — Text to Video

`POST /v1/videos` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.minimax.textToVideo.run({ ... })` |
| Python | `client.video.minimax.text_to_video.run(...)` |
| Java | `client.video().minimax().textToVideo().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | no | Fixed minimax-h3 |
| `workflow_id` | string | no | Workflow; this page uses text-to-video (omit to infer from inputs: first_image->fl2v, image_urls->multi-reference, none->text-to-video; CF super-res / 4-image / flexible-multi-ref / MJ cannot be inferred and must be set explicitly) |
| `prompt` | string | yes | Required. Text description (the new engine always requires prompt — including image-to-video and first/last-frame, e.g. "gentle camera push-in, soft light") |
| `ratio` | string | no | Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (ratio x resolution tier determine the output size; see the size table) |
| `resolution` | string | no | Resolution tier (case-insensitive): 480P / 768P / 1080P, default 1080P; the unit price varies by tier — see the pricing page |
| `duration` | integer | no | Duration (sec) integer 4~15, default 4 (alias: seconds) |
| `prompt_enhance` | boolean | no | Prompt enhancement (optional, boolean); defaults to on if omitted |

## pixverse

### PixVerse — Image / First-Last Frame Video

`POST /api/octoway/generator/pixverse` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.pixverse.imageToVideo.run({ ... })` |
| Python | `client.video.pixverse.image_to_video.run(...)` |
| Java | `client.video().pixverse().imageToVideo().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Sub-model: pixverse-v5.6 / pixverse-v6 / pixverse-c1 (see the sub-model table below) |
| `prompt` | string | no | Video description (optional; materials can drive generation) |
| `firstFrameUrl` | string | yes | First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls |
| `lastFrameUrl` | string | no | Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition) |
| `negativePrompt` | string | no | Negative prompt (optional) |
| `duration` | integer | no | Duration (sec), range depends on the sub-model (see table), default 5 |
| `resolution` | string | no | 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled |
| `generateAudio` | boolean | no | Whether to generate audio, default false (only pixverse-v6 / pixverse-c1; billed at the audio tier) |
| `enhancePrompt` | boolean | no | Whether to auto-enhance the prompt (optional) |
| `seed` | integer | no | Random seed (optional) |
| `returnFirstFrame` | boolean | no | Also return the first / last / given-second frame image of the result video (optional) |
| `returnLastFrame` | boolean | no | Also return the first / last / given-second frame image of the result video (optional) |
| `returnFrameAtSecond` | number | no | Also return the first / last / given-second frame image of the result video (optional) |

### PixVerse — Text to Video

`POST /api/octoway/generator/pixverse` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.pixverse.textToVideo.run({ ... })` |
| Python | `client.video.pixverse.text_to_video.run(...)` |
| Java | `client.video().pixverse().textToVideo().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Sub-model: pixverse-v5.6 / pixverse-v6 / pixverse-c1 (see the sub-model table below) |
| `prompt` | string | yes | Video description (required for text-to-video) |
| `negativePrompt` | string | no | Negative prompt (optional) |
| `duration` | integer | no | Duration (sec), range depends on the sub-model (see table), default 5 |
| `resolution` | string | no | 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled |
| `aspectRatio` | string | no | Aspect ratio, e.g. 16:9 / 9:16 / 1:1 |
| `generateAudio` | boolean | no | Whether to generate audio, default false (only pixverse-v6 / pixverse-c1; billed at the audio tier) |
| `enhancePrompt` | boolean | no | Whether to auto-enhance the prompt (optional) |
| `seed` | integer | no | Random seed (optional) |
| `returnFirstFrame` | boolean | no | Also return the first / last / given-second frame image of the result video (optional) |
| `returnLastFrame` | boolean | no | Also return the first / last / given-second frame image of the result video (optional) |
| `returnFrameAtSecond` | number | no | Also return the first / last / given-second frame image of the result video (optional) |

## qwen-video

### Qwen Video — Image to Video

`POST /api/octoway/generator/qwen` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.qwenVideo.imageToVideo.run({ ... })` |
| Python | `client.video.qwen_video.image_to_video.run(...)` |
| Java | `client.video().qwenVideo().imageToVideo().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | wan2.7-i2v / wan2.5-i2v-preview (audio on by default) / happyhorse-1.0-i2v / happyhorse-1.1-i2v / wan3.0-video / wan3.0-video-prime (all-in-one: pass imageUrls for image-to-video, lastFrameUrl for keyframes) / vidu/viduq3-pro_img2video (account not enabled, currently unavailable) |
| `imageUrls` | string[] | yes | Input image URL(s), usually first image is used as the first frame. Note: jpg / png only, no webp. For wan2.7-i2v continuation the first item may be a .mp4/.mov clip. |
| `lastFrameUrl` | string | no | Last frame URL (wan2.7-i2v first+last frame / continuation end frame) |
| `prompt` | string | no | Motion / camera prompt |
| `duration` | integer | no | Duration in seconds, default 5, affects billing; wan2.5-preview only 5 / 10; happyhorse 3-15; wan3.0-video/prime 2-30 (pass -1 for smart duration) |
| `aspectRatio` | string | no | Ratio / resolution mapping: 16:9 and 9:16 usually map to 1080P; 1:1 maps to 720P; 4:3/3:4 map to 480P |
| `audio` | boolean | no | Generate video with audio when supported |
| `audioUrl` | string | no | Optional audio URL |
| `webhookUrl` | string | no | Completion webhook URL |

### Qwen Video — Reference to Video

`POST /api/octoway/generator/qwen` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.qwenVideo.referenceToVideo.run({ ... })` |
| Python | `client.video.qwen_video.reference_to_video.run(...)` |
| Java | `client.video().qwenVideo().referenceToVideo().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | wan2.7-r2v / happyhorse-1.0-r2v / happyhorse-1.1-r2v / wan3.0-video / wan3.0-video-prime (all-in-one: pass reference imageUrls for reference-to-video) |
| `imageUrls` | string[] | yes | Reference image URL(s). Note: jpg / png only, no webp. happyhorse accepts 1-9 images; reference the Nth with [Image N] in the prompt |
| `prompt` | string | no | Video prompt / guidance instruction |
| `duration` | integer | no | Duration in seconds, default 5, affects billing; happyhorse 3-15; wan3.0-video/prime 2-30 (pass -1 for smart duration) |
| `aspectRatio` | string | no | Ratio / resolution mapping; happyhorse also supports 4:5 / 5:4 / 9:21 / 21:9 |
| `webhookUrl` | string | no | Completion webhook URL |

### Qwen Video — Text to Video

`POST /api/octoway/generator/qwen` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.qwenVideo.textToVideo.run({ ... })` |
| Python | `client.video.qwen_video.text_to_video.run(...)` |
| Java | `client.video().qwenVideo().textToVideo().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | wan2.7-t2v / wan2.5-t2v-preview / happyhorse-1.0-t2v / happyhorse-1.1-t2v / wan3.0-video / wan3.0-video-prime (all-in-one: no payload = text-to-video) |
| `prompt` | string | yes | Video prompt |
| `duration` | integer | no | Duration in seconds, default 5, affects billing; wan2.5-preview supports only 5 / 10; wan3.0-video/prime 2-30 (pass -1 for smart duration) |
| `aspectRatio` | string | no | Ratio / resolution mapping: 16:9 and 9:16 usually map to 1080P; 1:1 maps to 720P |
| `negativePrompt` | string | no | Negative prompt |
| `promptExtend` | boolean | no | Whether to extend the prompt, default true |
| `audioUrl` | string | no | Optional audio URL when supported |
| `webhookUrl` | string | no | Completion webhook URL |

### Qwen Video — Video Editing

`POST /api/octoway/generator/qwen` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.qwenVideo.videoEdit.run({ ... })` |
| Python | `client.video.qwen_video.video_edit.run(...)` |
| Java | `client.video().qwenVideo().videoEdit().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | wan2.7-videoedit / happyhorse-1.0-video-edit |
| `prompt` | string | yes | Edit instruction |
| `imageUrls` | string[] | no | First item is the source video URL (required, 2-10s, mp4/mov, <=100MB); the rest are reference images for local replacement (jpg/png; wan2.7 <=4, happyhorse <=5) |
| `duration` | integer | no | Output duration in seconds; default = same as input, truncates only within [2,10]. Post-paid: final charge follows real usage, not this value |
| `aspectRatio` | string | no | Ratio / resolution mapping |
| `webhookUrl` | string | no | Completion webhook URL |

## seedance2

### Seedance 2 — First/Last Frame Video

`POST /api/octoway/generator/seedance2` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.seedance2.frames.run({ ... })` |
| Python | `client.video.seedance2.frames.run(...)` |
| Java | `client.video().seedance2().frames().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | no | Fixed seedance2 |
| `firstFrameUrl` | string | yes | First-frame image URL (required) |
| `lastFrameUrl` | string | no | Last-frame image URL (optional; produces a first-to-last transition) |
| `prompt` | string | no | Transition / camera description (optional) |
| `seconds` | integer | no | Duration (sec) 4-15, default 5 (alias duration) |
| `resolution` | string | no | Resolution 480p / 720p, default 720p |
| `generateAudio` | boolean | no | Whether to generate audio, default false |

### Seedance 2 — Image to Video

`POST /api/octoway/generator/seedance2` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.seedance2.imageToVideo.run({ ... })` |
| Python | `client.video.seedance2.image_to_video.run(...)` |
| Java | `client.video().seedance2().imageToVideo().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | no | Fixed seedance2 |
| `prompt` | string | no | Video description (optional for image-to-video) |
| `imageUrls` | any[] | no | Reference image URL array (<=2, must be publicly reachable) |
| `seconds` | integer | no | Duration (sec) 4-15, default 5 |
| `resolution` | string | no | Resolution 480p / 720p, default 720p |
| `generateAudio` | boolean | no | Whether to generate audio, default false |

### Seedance 2 — Seedance 1.0 (Text / Image)

`POST /api/octoway/generator/seedance2` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.seedance2.seedance10.run({ ... })` |
| Python | `client.video.seedance2.seedance_1_0.run(...)` |
| Java | `client.video().seedance2().seedance10().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Sub-model: seedance-1.0-pro / seedance-1.0-pro-fast |
| `prompt` | string | no | Video description (required for text-to-video, optional with images) |
| `seconds` | integer | no | Duration (sec) 3-10, default 5 (alias duration) |
| `resolution` | string | no | 480P / 720P / 1080P / 2K / 4K, default 720P |
| `ratio` | string | no | Aspect ratio, e.g. 16:9 / 9:16 / 1:1 (image mode follows the first frame) |
| `imageUrls` | any[] | no | Image mode: ≤2 images used as first / last frame in order (or pass firstFrameUrl / lastFrameUrl) |
| `firstFrameUrl` | string | no | First / last frame image URL (optional) |
| `lastFrameUrl` | string | no | First / last frame image URL (optional) |
| `seed` | integer | no | Random seed (optional) |

### Seedance 2 — Text to Video

`POST /api/octoway/generator/seedance2` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.seedance2.textToVideo.run({ ... })` |
| Python | `client.video.seedance2.text_to_video.run(...)` |
| Java | `client.video().seedance2().textToVideo().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | no | Fixed seedance2 (default) |
| `prompt` | string | yes | Video description |
| `seconds` | integer | no | Duration (sec) 4-15, default 5 (alias duration) |
| `resolution` | string | no | Resolution 480p / 720p, default 720p (1080p downgrades to 720p) |
| `ratio` | string | no | Ratio auto / 21:9 / 16:9 / 4:3 / 1:1 / 3:4 / 9:16 (or use size) |
| `size` | string | no | Pixel size e.g. 1280x720 (or use ratio) |
| `generateAudio` | boolean | no | Whether to generate audio, default false |
| `seed` | integer | no | Random seed (optional) |

## sora2

### Sora 2 — Image to Video

`POST /api/octoway/generator/sora2` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.sora2.imageToVideo.run({ ... })` |
| Python | `client.video.sora2.image_to_video.run(...)` |
| Java | `client.video().sora2().imageToVideo().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | no | Fixed sora-2 |
| `prompt` | string | yes | Video description |
| `url` | string | yes | Input image URL |
| `aspectRatio` | string | no | Ratio 16:9 / 9:16 |
| `duration` | integer | no | Duration (sec) 4 / 8 / 12 |

### Sora 2 — Text to Video

`POST /api/octoway/generator/sora2` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.sora2.textToVideo.run({ ... })` |
| Python | `client.video.sora2.text_to_video.run(...)` |
| Java | `client.video().sora2().textToVideo().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | no | Fixed sora-2 |
| `prompt` | string | yes | Video description |
| `aspectRatio` | string | no | Ratio 16:9 / 9:16, default 9:16 |
| `duration` | integer | no | Duration (sec) 4 / 8 / 12, default 8 |
| `size` | string | no | small / large (no billing impact) |

## veo

### Google Veo — Text to Video (Fast)

`POST /api/octoway/generator/veo` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.veo.fast.run({ ... })` |
| Python | `client.video.veo.fast.run(...)` |
| Java | `client.video().veo().fast().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | veo-3.1-fast |
| `prompt` | string | yes | Video description |
| `aspectRatio` | string | no | Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (each maps to a fixed resolution; see the size table; resolution auto-selected, no extra charge) |
| `duration` | integer | no | Duration (sec) 4 / 6 / 8, default 6 |
| `hd` | boolean | no | 720P by default; true outputs 1080P (extra +20) |
| `enableTranslation` | boolean | no | Translate the prompt, default false |

### Google Veo — First/Last Frame Video

`POST /api/octoway/generator/veo` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.veo.frames.run({ ... })` |
| Python | `client.video.veo.frames.run(...)` |
| Java | `client.video().veo().frames().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | veo-3.1 / veo-3.1-fast |
| `firstFrameUrl` | string | yes | First frame image URL |
| `lastFrameUrl` | string | yes | Last frame image URL |
| `prompt` | string | no | Transition description |
| `duration` | integer | no | Duration (sec) 4 / 6 / 8 |

### Google Veo — Image to Video

`POST /api/octoway/generator/veo` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.veo.imageToVideo.run({ ... })` |
| Python | `client.video.veo.image_to_video.run(...)` |
| Java | `client.video().veo().imageToVideo().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | veo-3.1-standard |
| `imageUrls` | string[] | yes | Input images (required) |
| `prompt` | string | no | Video description |
| `aspectRatio` | string | no | Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (each maps to a fixed resolution; see the size table; resolution auto-selected, no extra charge) |
| `duration` | integer | no | Duration (sec) 4 / 6 / 8, default 6 |
| `enableTranslation` | boolean | no | Translate the prompt, default false |
| `enableExtendImg` | boolean | no | Extend the input image, default false |

### Google Veo — Text to Video (Standard)

`POST /api/octoway/generator/veo` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.veo.textToVideo.run({ ... })` |
| Python | `client.video.veo.text_to_video.run(...)` |
| Java | `client.video().veo().textToVideo().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | veo-3.1 |
| `prompt` | string | yes | Video description |
| `aspectRatio` | string | no | Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (each maps to a fixed resolution; see the size table; resolution auto-selected, no extra charge) |
| `duration` | integer | no | Duration (sec) 4 / 6 / 8, default 6 |
| `hd` | boolean | no | 1080P output (extra +20) |
| `enableTranslation` | boolean | no | Translate the prompt, default false |

## vidu

### Vidu — Image / First-Last Frame Video

`POST /api/octoway/generator/vidu` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.vidu.imageToVideo.run({ ... })` |
| Python | `client.video.vidu.image_to_video.run(...)` |
| Java | `client.video().vidu().imageToVideo().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Sub-model: vidu-q4-preview / vidu-q3-pro / vidu-q3-turbo / vidu-q2-pro / vidu-q2-turbo (see the sub-model table below) |
| `prompt` | string | no | Video description (optional; materials can drive generation) |
| `firstFrameUrl` | string | yes | First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls |
| `lastFrameUrl` | string | no | Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition) |
| `negativePrompt` | string | no | Negative prompt (optional) |
| `duration` | integer | no | Duration (sec), range depends on the sub-model (see table), default 5 |
| `resolution` | string | no | 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled |
| `enhancePrompt` | boolean | no | Whether to auto-enhance the prompt (optional) |
| `seed` | integer | no | Random seed (optional) |
| `returnFirstFrame` | boolean | no | Also return the first / last / given-second frame image of the result video (optional) |
| `returnLastFrame` | boolean | no | Also return the first / last / given-second frame image of the result video (optional) |
| `returnFrameAtSecond` | number | no | Also return the first / last / given-second frame image of the result video (optional) |

### Vidu — Reference to Video

`POST /api/octoway/generator/vidu` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.vidu.referenceToVideo.run({ ... })` |
| Python | `client.video.vidu.reference_to_video.run(...)` |
| Java | `client.video().vidu().referenceToVideo().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Sub-model: vidu-q4-preview / vidu-q3 / vidu-q3-turbo / vidu-q3-mix / vidu-q3-ad / vidu-q3-drama / vidu-q2 / vidu-q2-pro (see the sub-model table below) |
| `prompt` | string | no | Video description (optional; materials can drive generation) |
| `imageUrls` | any[] | no | Reference image URL array (≤7, publicly reachable); send at least one of imageUrls / videoUrls |
| `negativePrompt` | string | no | Negative prompt (optional) |
| `duration` | integer | no | Duration (sec), range depends on the sub-model (see table), default 5 |
| `resolution` | string | no | 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled |
| `aspectRatio` | string | no | Aspect ratio, e.g. 16:9 / 9:16 / 1:1 |
| `enhancePrompt` | boolean | no | Whether to auto-enhance the prompt (optional) |
| `seed` | integer | no | Random seed (optional) |
| `returnFirstFrame` | boolean | no | Also return the first / last / given-second frame image of the result video (optional) |
| `returnLastFrame` | boolean | no | Also return the first / last / given-second frame image of the result video (optional) |
| `returnFrameAtSecond` | number | no | Also return the first / last / given-second frame image of the result video (optional) |

### Vidu — Text to Video

`POST /api/octoway/generator/vidu` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.vidu.textToVideo.run({ ... })` |
| Python | `client.video.vidu.text_to_video.run(...)` |
| Java | `client.video().vidu().textToVideo().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Sub-model: vidu-q3-pro / vidu-q3-turbo / vidu-q2 (see the sub-model table below) |
| `prompt` | string | yes | Video description (required for text-to-video) |
| `negativePrompt` | string | no | Negative prompt (optional) |
| `duration` | integer | no | Duration (sec), range depends on the sub-model (see table), default 5 |
| `resolution` | string | no | 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled |
| `aspectRatio` | string | no | Aspect ratio, e.g. 16:9 / 9:16 / 1:1 |
| `enhancePrompt` | boolean | no | Whether to auto-enhance the prompt (optional) |
| `seed` | integer | no | Random seed (optional) |
| `returnFirstFrame` | boolean | no | Also return the first / last / given-second frame image of the result video (optional) |
| `returnLastFrame` | boolean | no | Also return the first / last / given-second frame image of the result video (optional) |
| `returnFrameAtSecond` | number | no | Also return the first / last / given-second frame image of the result video (optional) |

## viral-clone

### Viral Clone — Motion clone

`POST /api/octoway/generator/viralclone` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.viralClone.motion.run({ ... })` |
| Python | `client.video.viral_clone.motion.run(...)` |
| Java | `client.video().viralClone().motion().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | viral-clone-flash (advanced) / viral-clone-pro (pro) |
| `cloneMode` | string | no | Clone type; motion on this page (defaults to script when omitted) |
| `videoUrls` | string[] | yes | Viral reference video URL, exactly 1 (must be publicly accessible) |
| `duration` | number | yes | Use the reference video length (seconds, rounded up): the result follows the reference video; this is used for billing only. flash ≤15, pro ≤30 |
| `resolution` | string | no | 720P (default) / 1080P |
| `aspectRatio` | string | no | 9:16 / 16:9 / 3:4 / 4:3 / 1:1 / 21:9; pro also accepts adaptive (match the reference video). Omit to auto-pick 9:16 or 16:9 from the reference video |
| `prompt` | string | no | Extra requirements (optional), e.g. scene, mood, selling points |
| `imageUrls` | string[] | no | Product image URLs (optional, ≤10); omit for non-commerce videos |
| `productName` | string | no | Product name (optional) |
| `productDescription` | string | no | Selling-point description (optional) |
| `personaImages` | string[] | no | Person reference images (optional, ≤10) to set the on-screen person |
| `personaGender` | string | no | Model gender: male / female / any |
| `personaAge` | string | no | Age group: teenager / youth / middle_aged / senior |
| `personaEthnicity` | string | no | Appearance: caucasian / asian / latino / african / middle_eastern |
| `personaBodyType` | string | no | Body type: slim / standard / athletic / chubby |
| `outfitUrls` | string[] | no | Outfit reference images (motion clone only, ≤10). With several outfits they are applied in order as the reference video cuts between shots |
| `backgroundUrls` | string[] | no | Background / scene reference images (motion clone only, ≤10) |

### Viral Clone — Script clone

`POST /api/octoway/generator/viralclone` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.viralClone.script.run({ ... })` |
| Python | `client.video.viral_clone.script.run(...)` |
| Java | `client.video().viralClone().script().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | viral-clone-flash (advanced) / viral-clone-pro (pro) |
| `cloneMode` | string | no | Clone type; script on this page (defaults to script when omitted) |
| `videoUrls` | string[] | yes | Viral reference video URL, exactly 1 (must be publicly accessible) |
| `imageUrls` | string[] | yes | Product image URLs, 1-10 images |
| `duration` | number | yes | Output length in seconds: flash 2-15, pro 4-30. Also the billed seconds |
| `resolution` | string | no | 720P (default) / 1080P |
| `aspectRatio` | string | no | 9:16 / 16:9 / 3:4 / 4:3 / 1:1 / 21:9; pro also accepts adaptive (match the reference video). Omit to auto-pick 9:16 or 16:9 from the reference video |
| `prompt` | string | no | Extra requirements (optional), e.g. scene, mood, selling points |
| `productName` | string | no | Product name (optional) |
| `productDescription` | string | no | Selling-point description (optional) |
| `personaImages` | string[] | no | Person reference images (optional, ≤10) to set the on-screen person |
| `personaGender` | string | no | Model gender: male / female / any |
| `personaAge` | string | no | Age group: teenager / youth / middle_aged / senior |
| `personaEthnicity` | string | no | Appearance: caucasian / asian / latino / african / middle_eastern |
| `personaBodyType` | string | no | Body type: slim / standard / athletic / chubby |
| `language` | string | no | Voice-over language (script clone only): zh / en / ja / ko / es / pt / de / fr / it / pl / instrumental (no voice-over) |
| `market` | string | no | Target market (script clone only), affects localization: north_america / europe / china / japan / korea / sea / brazil |

## vpro

### VPro Video — Image / First-Last Frame Video

`POST /api/octoway/generator/vpro` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.vpro.imageToVideo.run({ ... })` |
| Python | `client.video.vpro.image_to_video.run(...)` |
| Java | `client.video().vpro().imageToVideo().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Sub-model: minimax-h3-v / seedance-2.0 / seedance-2.0-fast / seedance-2.5 (see the sub-model table below) |
| `prompt` | string | no | Video description (optional; materials can drive generation) |
| `firstFrameUrl` | string | yes | First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls |
| `lastFrameUrl` | string | no | Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition) |
| `negativePrompt` | string | no | Negative prompt (optional) |
| `duration` | integer | no | Duration (sec), range depends on the sub-model (see table), default 5 |
| `resolution` | string | no | 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled |
| `enhancePrompt` | boolean | no | Whether to auto-enhance the prompt (optional) |
| `seed` | integer | no | Random seed (optional) |
| `returnFirstFrame` | boolean | no | Also return the first / last / given-second frame image of the result video (optional) |
| `returnLastFrame` | boolean | no | Also return the first / last / given-second frame image of the result video (optional) |
| `returnFrameAtSecond` | number | no | Also return the first / last / given-second frame image of the result video (optional) |

### VPro Video — Reference to Video

`POST /api/octoway/generator/vpro` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.vpro.referenceToVideo.run({ ... })` |
| Python | `client.video.vpro.reference_to_video.run(...)` |
| Java | `client.video().vpro().referenceToVideo().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Sub-model: minimax-h3-v / seedance-2.0 / seedance-2.0-fast / seedance-2.5 (see the sub-model table below) |
| `prompt` | string | no | Video description (optional; materials can drive generation) |
| `imageUrls` | any[] | no | Reference image URL array (≤7, publicly reachable); send at least one of imageUrls / videoUrls |
| `negativePrompt` | string | no | Negative prompt (optional) |
| `duration` | integer | no | Duration (sec), range depends on the sub-model (see table), default 5 |
| `resolution` | string | no | 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled |
| `aspectRatio` | string | no | Aspect ratio: 21:9 / 16:9 / 4:3 / 1:1 / 3:4 / 9:16 |
| `enhancePrompt` | boolean | no | Whether to auto-enhance the prompt (optional) |
| `seed` | integer | no | Random seed (optional) |
| `returnFirstFrame` | boolean | no | Also return the first / last / given-second frame image of the result video (optional) |
| `returnLastFrame` | boolean | no | Also return the first / last / given-second frame image of the result video (optional) |
| `returnFrameAtSecond` | number | no | Also return the first / last / given-second frame image of the result video (optional) |

### VPro Video — Text to Video

`POST /api/octoway/generator/vpro` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.video.vpro.textToVideo.run({ ... })` |
| Python | `client.video.vpro.text_to_video.run(...)` |
| Java | `client.video().vpro().textToVideo().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Sub-model: minimax-h3-v / seedance-2.0 / seedance-2.0-fast / seedance-2.5 (see the sub-model table below) |
| `prompt` | string | yes | Video description (required for text-to-video) |
| `negativePrompt` | string | no | Negative prompt (optional) |
| `duration` | integer | no | Duration (sec), range depends on the sub-model (see table), default 5 |
| `resolution` | string | no | 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled |
| `aspectRatio` | string | no | Aspect ratio: 21:9 / 16:9 / 4:3 / 1:1 / 3:4 / 9:16 |
| `enhancePrompt` | boolean | no | Whether to auto-enhance the prompt (optional) |
| `seed` | integer | no | Random seed (optional) |
| `returnFirstFrame` | boolean | no | Also return the first / last / given-second frame image of the result video (optional) |
| `returnLastFrame` | boolean | no | Also return the first / last / given-second frame image of the result video (optional) |
| `returnFrameAtSecond` | number | no | Also return the first / last / given-second frame image of the result video (optional) |

