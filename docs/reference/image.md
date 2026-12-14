<!-- GENERATED FILE — do not edit by hand. Regenerate with `node scripts/gen/index.mjs docs`. -->
# Image generation

23 capabilities. Every method is available in the Node, Python and Java SDKs with the same name (`camelCase` in Node and Java, `snake_case` in Python). Asynchronous capabilities also have `submit` (returns a task) next to `run`. See [Tasks](../tasks.md) for how waiting works.

## hunyuan-image

### Tencent Hunyuan Image · 3D — 3D Model Generation

`POST /api/octoway/generator/hunyuan` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.image.hunyuanImage._3d.run({ ... })` |
| Python | `client.image.hunyuan_image._3d.run(...)` |
| Java | `client.image().hunyuanImage()._3d().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | hunyuan-3d-3.1 / hunyuan-3d-3.1-geometry |
| `prompt` | string | no | Text description (or imageUrls) |
| `imageUrls` | any[] | no | A single reference image (array with 1 item; or prompt) |
| `seed` | integer | no | Random seed (optional) |

### Tencent Hunyuan Image · 3D — Reference to Image

`POST /api/octoway/generator/hunyuan` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.image.hunyuanImage.imageToImage.run({ ... })` |
| Python | `client.image.hunyuan_image.image_to_image.run(...)` |
| Java | `client.image().hunyuanImage().imageToImage().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Sub-model: hunyuan-image-3.5-preview / hunyuan-image-3.0 |
| `prompt` | string | no | Image description (optional) |
| `imageUrls` | any[] | yes | Reference image URL array (publicly reachable); limit per the table |
| `aspectRatio` | string | no | Aspect ratio, e.g. 1:1 / 16:9 / 9:16 |
| `negativePrompt` | string | no | Negative prompt / random seed / auto-enhance prompt (optional) |
| `seed` | integer | no | Negative prompt / random seed / auto-enhance prompt (optional) |
| `enhancePrompt` | boolean | no | Negative prompt / random seed / auto-enhance prompt (optional) |

### Tencent Hunyuan Image · 3D — Panorama

`POST /api/octoway/generator/hunyuan` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.image.hunyuanImage.panorama.run({ ... })` |
| Python | `client.image.hunyuan_image.panorama.run(...)` |
| Java | `client.image().hunyuanImage().panorama().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Fixed hunyuan-world-panorama-2.1 |
| `prompt` | string | yes | Scene description |
| `negativePrompt` | string | no | Negative prompt / random seed / auto-enhance prompt (optional) |
| `seed` | integer | no | Negative prompt / random seed / auto-enhance prompt (optional) |
| `enhancePrompt` | boolean | no | Negative prompt / random seed / auto-enhance prompt (optional) |

### Tencent Hunyuan Image · 3D — Text to Image

`POST /api/octoway/generator/hunyuan` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.image.hunyuanImage.textToImage.run({ ... })` |
| Python | `client.image.hunyuan_image.text_to_image.run(...)` |
| Java | `client.image().hunyuanImage().textToImage().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Sub-model: hunyuan-image-3.5-preview / hunyuan-image-3.0 |
| `prompt` | string | yes | Image description |
| `aspectRatio` | string | no | Aspect ratio, e.g. 1:1 / 16:9 / 9:16 |
| `negativePrompt` | string | no | Negative prompt / random seed / auto-enhance prompt (optional) |
| `seed` | integer | no | Negative prompt / random seed / auto-enhance prompt (optional) |
| `enhancePrompt` | boolean | no | Negative prompt / random seed / auto-enhance prompt (optional) |

## kling-image

### Kling Image — Reference to Image

`POST /api/octoway/generator/kling` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.image.klingImage.imageToImage.run({ ... })` |
| Python | `client.image.kling_image.image_to_image.run(...)` |
| Java | `client.image().klingImage().imageToImage().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Sub-model: kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1 |
| `prompt` | string | no | Image description (optional) |
| `imageUrls` | any[] | yes | Reference image URL array (publicly reachable); limit per the table |
| `resolution` | string | no | 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1 (others use the default output and reject it) |
| `aspectRatio` | string | no | Aspect ratio, e.g. 1:1 / 16:9 / 9:16 |
| `numImages` | integer | no | Number of images 1-9, billed per image, default 1 (only kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1) |
| `negativePrompt` | string | no | Negative prompt / random seed / auto-enhance prompt (optional) |
| `seed` | integer | no | Negative prompt / random seed / auto-enhance prompt (optional) |
| `enhancePrompt` | boolean | no | Negative prompt / random seed / auto-enhance prompt (optional) |

### Kling Image — Text to Image

`POST /api/octoway/generator/kling` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.image.klingImage.textToImage.run({ ... })` |
| Python | `client.image.kling_image.text_to_image.run(...)` |
| Java | `client.image().klingImage().textToImage().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Sub-model: kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1 |
| `prompt` | string | yes | Image description |
| `resolution` | string | no | 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1 (others use the default output and reject it) |
| `aspectRatio` | string | no | Aspect ratio, e.g. 1:1 / 16:9 / 9:16 |
| `numImages` | integer | no | Number of images 1-9, billed per image, default 1 (only kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1) |
| `negativePrompt` | string | no | Negative prompt / random seed / auto-enhance prompt (optional) |
| `seed` | integer | no | Negative prompt / random seed / auto-enhance prompt (optional) |
| `enhancePrompt` | boolean | no | Negative prompt / random seed / auto-enhance prompt (optional) |

## mingmou-image

### Tencent Mingmou Image — Text to Image

`POST /api/octoway/generator/mingmou` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.image.mingmouImage.textToImage.run({ ... })` |
| Python | `client.image.mingmou_image.text_to_image.run(...)` |
| Java | `client.image().mingmouImage().textToImage().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Sub-model: mingmou-image-1.0 |
| `prompt` | string | yes | Image description |
| `aspectRatio` | string | no | Aspect ratio, e.g. 1:1 / 16:9 / 9:16 |
| `negativePrompt` | string | no | Negative prompt / random seed / auto-enhance prompt (optional) |
| `seed` | integer | no | Negative prompt / random seed / auto-enhance prompt (optional) |
| `enhancePrompt` | boolean | no | Negative prompt / random seed / auto-enhance prompt (optional) |

## mj

### Midjourney — Text to Image

`POST /api/octoway/generator/mj` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.image.mj.textToImage.run({ ... })` |
| Python | `client.image.mj.text_to_image.run(...)` |
| Java | `client.image().mj().textToImage().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Sub-model: mj-v8.2 / mj-v8.1 / mj-v7 / mj-niji7 |
| `prompt` | string | yes | Image description |
| `aspectRatio` | string | no | Aspect ratio, e.g. 1:1 / 16:9 / 9:16 |
| `negativePrompt` | string | no | Negative prompt / random seed / auto-enhance prompt (optional) |
| `seed` | integer | no | Negative prompt / random seed / auto-enhance prompt (optional) |
| `enhancePrompt` | boolean | no | Negative prompt / random seed / auto-enhance prompt (optional) |

## nano

### Nano Banana — Image to Image

`POST /api/octoway/generator/nano` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.image.nano.imageToImage.run({ ... })` |
| Python | `client.image.nano.image_to_image.run(...)` |
| Java | `client.image().nano().imageToImage().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | no | Same as above |
| `prompt` | string | yes | Image description |
| `filesUrl` | string[] | yes | Reference image URL(s) |
| `numImages` | integer | no | Number of images 1-4 |
| `aspectRatio` | string | no | Output ratio |

### Nano Banana — Synchronous call (Gemini protocol)

`POST /v1beta/models/{model}:generateContent` — synchronous; `run` returns the result directly.

| Language | Call |
| --- | --- |
| Node | `client.image.nano.syncCall.run({ ... })` |
| Python | `client.image.nano.sync_call.run(...)` |
| Java | `client.image().nano().syncCall().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Model id in the URL path (tier mapping): gemini-2.5-flash-image (Nano, 1K) / gemini-3-pro-image-preview (Nano Pro, 1K/2K/4K) / gemini-3.1-flash-image-preview (Nano 2, 1K/2K/4K) |
| `contents` | any[] | yes | Native Gemini contents array; each item has role and parts[]. Text-to-image usually needs a single role="user" item. |
| `generationConfig` | object | yes | Generation config object; see the sub-fields below |

### Nano Banana — multipart form upload (text-to-image / image-to-image)

`POST /v1beta/models/{model}:generateContent` — synchronous; `run` returns the result directly.

| Language | Call |
| --- | --- |
| Node | `client.image.nano.syncCallMultipart.run({ ... })` |
| Python | `client.image.nano.sync_call_multipart.run(...)` |
| Java | `client.image().nano().syncCallMultipart().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Model id in the URL path (tier mapping): gemini-2.5-flash-image (Nano, 1K) / gemini-3-pro-image-preview (Nano Pro, 1K/2K/4K) / gemini-3.1-flash-image-preview (Nano 2). model comes from the URL path only, never a form field. |
| `prompt` | string | yes | Text prompt: describes the image for text-to-image, or the edit instruction for image-to-image |
| `image` | file | no | Reference image file (for image-to-image). Repeat the field for up to 4 images: -F image=@a.png -F image=@b.png; omit for text-to-image. png / jpg / webp |
| `n` | number | no | Number of images, max 4 (maps to generationConfig.candidateCount), default 1; charged per image (xN) and settled by the number of successful images |

### Nano Banana — Text to Image

`POST /api/octoway/generator/nano` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.image.nano.textToImage.run({ ... })` |
| Python | `client.image.nano.text_to_image.run(...)` |
| Java | `client.image().nano().textToImage().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | no | nano-banana / -pro / -2 / -2.1 / -3, default nano-banana |
| `prompt` | string | yes | Image description |
| `numImages` | integer | no | Number of images 1-4, default 1 |
| `aspectRatio` | string | no | Output ratio (banana/pro: 21:9 1:1 4:3 3:2 2:3 5:4 4:5 3:4 16:9 9:16 auto; nano-banana-2 / nano-banana-2.1 / nano-banana-3 also 1:4 1:8 4:1 8:1, and on nano-banana-2.1 / nano-banana-3 those four are 1K only) |
| `resolution` | string | no | Resolution: 1K / 2K / 4K, default 1K (nano-banana standard is 1K only; nano-banana-pro / nano-banana-2 / nano-banana-2.1 / nano-banana-3 support 2K/4K) |
| `outputFormat` | string | no | Output format (optional) |

## qwen

### Qwen Image — Image Editing

`POST /api/octoway/generator/qwen` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.image.qwen.imageEdit.run({ ... })` |
| Python | `client.image.qwen.image_edit.run(...)` |
| Java | `client.image().qwen().imageEdit().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | qwen-image-edit-plus / wan2.5-i2i-preview |
| `prompt` | string | yes | Edit instruction |
| `imageUrls` | string[] | yes | Image URL(s) to edit |
| `aspectRatio` | string | no | Output ratio |
| `numImages` | integer | no | Number of images, default 1 |
| `webhookUrl` | string | no | Completion webhook URL |

### Qwen Image — Text to Image

`POST /api/octoway/generator/qwen` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.image.qwen.textToImage.run({ ... })` |
| Python | `client.image.qwen.text_to_image.run(...)` |
| Java | `client.image().qwen().textToImage().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | qwen-image / qwen-image-plus / qwen-image-2.0 / qwen-image-2.0-pro / qwen-image-max / qwen-image-plus-2026-01-09 / wan2.7-image / wan2.7-image-pro / wan2.5-t2i-preview |
| `prompt` | string | yes | Image description |
| `aspectRatio` | string | no | Output ratio: 1:1 / 16:9 / 9:16 / 4:3 / 3:4 / 2:3 / 3:2 / 21:9 |
| `numImages` | integer | no | Number of images, default 1 (affects billing) |
| `negativePrompt` | string | no | Negative prompt |
| `promptExtend` | boolean | no | Whether to extend the prompt, default true |
| `webhookUrl` | string | no | Completion webhook URL |

## seedream

### Seedream — Reference to Image

`POST /api/octoway/generator/seedream` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.image.seedream.imageToImage.run({ ... })` |
| Python | `client.image.seedream.image_to_image.run(...)` |
| Java | `client.image().seedream().imageToImage().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Sub-model: seedream-5.0-pro / seedream-5.0-lite / seedream-4.5 / seedream-4.0 |
| `prompt` | string | no | Image description (optional) |
| `imageUrls` | any[] | yes | Reference image URL array (publicly reachable); limit per the table |
| `resolution` | string | no | 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by seedream-5.0-pro / seedream-5.0-lite / seedream-4.5 / seedream-4.0 (others use the default output and reject it) |
| `aspectRatio` | string | no | Aspect ratio, e.g. 1:1 / 16:9 / 9:16 |
| `negativePrompt` | string | no | Negative prompt / random seed / auto-enhance prompt (optional) |
| `seed` | integer | no | Negative prompt / random seed / auto-enhance prompt (optional) |
| `enhancePrompt` | boolean | no | Negative prompt / random seed / auto-enhance prompt (optional) |

### Seedream — Text to Image

`POST /api/octoway/generator/seedream` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.image.seedream.textToImage.run({ ... })` |
| Python | `client.image.seedream.text_to_image.run(...)` |
| Java | `client.image().seedream().textToImage().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Sub-model: seedream-5.0-pro / seedream-5.0-lite / seedream-4.5 / seedream-4.0 |
| `prompt` | string | yes | Image description |
| `resolution` | string | no | 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by seedream-5.0-pro / seedream-5.0-lite / seedream-4.5 / seedream-4.0 (others use the default output and reject it) |
| `aspectRatio` | string | no | Aspect ratio, e.g. 1:1 / 16:9 / 9:16 |
| `negativePrompt` | string | no | Negative prompt / random seed / auto-enhance prompt (optional) |
| `seed` | integer | no | Negative prompt / random seed / auto-enhance prompt (optional) |
| `enhancePrompt` | boolean | no | Negative prompt / random seed / auto-enhance prompt (optional) |

## gpt-image

### GPT-Image — Image to Image

`POST /api/octoway/generator/gpt-image` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.image.gptImage.imageToImage.run({ ... })` |
| Python | `client.image.gpt_image.image_to_image.run(...)` |
| Java | `client.image().gptImage().imageToImage().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | gpt-image-1 / gpt-image-1.5 / gpt-image-2 / gpt-image-2.5-flare / gpt-image-2.5-sunburst |
| `prompt` | string | yes | Image description (1–4000 chars) |
| `filesUrl` | string[] | yes | Reference image URL(s) |
| `size` | string | no | Prefer official pixel sizes (default 1024x1024). Square 1024x1024 / 2048x2048(2K); landscape 1536x1024 / 1792x1024 / 1920x1080 / 2048x1152(2K) / 3840x2160(4K); portrait 1024x1536 / 1024x1792 / 1080x1920 / 2160x3840(4K). Ratio aliases 1:1 / 2:3 / 3:2 / 16:9 / 9:16 are legacy-only (not recommended); invalid/missing falls back to 1024x1024 |

### GPT-Image — Synchronous call (GPT-Image)

`POST /v1/images/generations` — synchronous; `run` returns the result directly.

| Language | Call |
| --- | --- |
| Node | `client.image.gptImage.syncCall.run({ ... })` |
| Python | `client.image.gpt_image.sync_call.run(...)` |
| Java | `client.image().gptImage().syncCall().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | gpt-image-1 / gpt-image-1.5 / gpt-image-2 / gpt-image-2.5-flare / gpt-image-2.5-sunburst |
| `prompt` | string | yes | Image description |
| `size` | string | no | Output size (official pixels, default 1024x1024) |
| `response_format` | string | no | url (a stable, long-lived link on our CDN — it does not expire shortly after generation) or b64_json (inline image data; gpt-image-1 often returns this) |

### GPT-Image — Image-to-image (edits)

`POST /v1/images/edits` — synchronous; `run` returns the result directly.

| Language | Call |
| --- | --- |
| Node | `client.image.gptImage.syncCallEdits.run({ ... })` |
| Python | `client.image.gpt_image.sync_call_edits.run(...)` |
| Java | `client.image().gptImage().syncCallEdits().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | gpt-image-1 / gpt-image-1.5 / gpt-image-2 / gpt-image-2.5-flare / gpt-image-2.5-sunburst |
| `image` | file[] | yes | Reference image file(s) (repeat the image[] field for multiple). png / jpg / webp |
| `prompt` | string | yes | Edit / redraw description |
| `mask` | file | no | Optional. Inpainting mask (transparent area = region to redraw); must match the reference image size |
| `size` | string | no | Output size (official pixels, default 1024x1024) |
| `response_format` | string | no | url (our CDN link) or b64_json (inline image data) |

### GPT-Image — Image variations

`POST /v1/images/variations` — synchronous; `run` returns the result directly.

| Language | Call |
| --- | --- |
| Node | `client.image.gptImage.syncCallVariations.run({ ... })` |
| Python | `client.image.gpt_image.sync_call_variations.run(...)` |
| Java | `client.image().gptImage().syncCallVariations().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | gpt-image-1 / gpt-image-1.5 / gpt-image-2 / gpt-image-2.5-flare / gpt-image-2.5-sunburst |
| `image` | file[] | yes | Reference image file (single). png / jpg / webp |
| `size` | string | no | Output size (official pixels, default 1024x1024) |
| `response_format` | string | no | url (our CDN link) or b64_json (inline image data) |

### GPT-Image — Text to Image

`POST /api/octoway/generator/gpt-image` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.image.gptImage.textToImage.run({ ... })` |
| Python | `client.image.gpt_image.text_to_image.run(...)` |
| Java | `client.image().gptImage().textToImage().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | gpt-image-1 / gpt-image-1.5 / gpt-image-2 / gpt-image-2.5-flare / gpt-image-2.5-sunburst |
| `prompt` | string | yes | Image description (1–4000 chars) |
| `size` | string | no | Prefer official pixel sizes (default 1024x1024). Square 1024x1024 / 2048x2048(2K); landscape 1536x1024 / 1792x1024 / 1920x1080 / 2048x1152(2K) / 3840x2160(4K); portrait 1024x1536 / 1024x1792 / 1080x1920 / 2160x3840(4K). Ratio aliases 1:1 / 2:3 / 3:2 / 16:9 / 9:16 are legacy-only (not recommended); invalid/missing falls back to 1024x1024 |

## vidu-image

### Vidu Image — Reference to Image

`POST /api/octoway/generator/vidu` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.image.viduImage.imageToImage.run({ ... })` |
| Python | `client.image.vidu_image.image_to_image.run(...)` |
| Java | `client.image().viduImage().imageToImage().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Sub-model: vidu-image-q2 |
| `prompt` | string | no | Image description (optional) |
| `imageUrls` | any[] | yes | Reference image URL array (publicly reachable); limit per the table |
| `resolution` | string | no | 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by vidu-image-q2 (others use the default output and reject it) |
| `aspectRatio` | string | no | Aspect ratio, e.g. 1:1 / 16:9 / 9:16 |
| `negativePrompt` | string | no | Negative prompt / random seed / auto-enhance prompt (optional) |
| `seed` | integer | no | Negative prompt / random seed / auto-enhance prompt (optional) |
| `enhancePrompt` | boolean | no | Negative prompt / random seed / auto-enhance prompt (optional) |

### Vidu Image — Text to Image

`POST /api/octoway/generator/vidu` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.image.viduImage.textToImage.run({ ... })` |
| Python | `client.image.vidu_image.text_to_image.run(...)` |
| Java | `client.image().viduImage().textToImage().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Sub-model: vidu-image-q2 |
| `prompt` | string | yes | Image description |
| `resolution` | string | no | 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by vidu-image-q2 (others use the default output and reject it) |
| `aspectRatio` | string | no | Aspect ratio, e.g. 1:1 / 16:9 / 9:16 |
| `negativePrompt` | string | no | Negative prompt / random seed / auto-enhance prompt (optional) |
| `seed` | integer | no | Negative prompt / random seed / auto-enhance prompt (optional) |
| `enhancePrompt` | boolean | no | Negative prompt / random seed / auto-enhance prompt (optional) |

