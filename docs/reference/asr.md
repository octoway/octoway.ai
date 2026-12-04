<!-- GENERATED FILE — do not edit by hand. Regenerate with `node scripts/gen/index.mjs docs`. -->
# Speech recognition

2 capabilities. Every method is available in the Node, Python and Java SDKs with the same name (`camelCase` in Node and Java, `snake_case` in Python). Asynchronous capabilities also have `submit` (returns a task) next to `run`. See [Tasks](../tasks.md) for how waiting works.

## qwen-asr

### Qwen ASR — Fast Recognition (Text)

`POST /api/octoway/generator/qwen` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.asr.qwenAsr.fastRecognition.run({ ... })` |
| Python | `client.asr.qwen_asr.fast_recognition.run(...)` |
| Java | `client.asr().qwenAsr().fastRecognition().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | qwen3-asr-flash |
| `audioUrl` | string | yes | Input audio file URL (replaces prompt; ASR has no prompt). |
| `duration` | integer | yes | ⚠️ Input audio duration in seconds — drives billing. Default 5; always pass the real length or billing is badly underestimated. |
| `webhookUrl` | string | no | Completion webhook URL (optional). |

### Qwen ASR — File Transcription

`POST /api/octoway/generator/qwen` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.asr.qwenAsr.fileTranscription.run({ ... })` |
| Python | `client.asr.qwen_asr.file_transcription.run(...)` |
| Java | `client.asr().qwenAsr().fileTranscription().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | fun-asr / fun-asr-mtl (multilingual) / qwen3-asr-flash-filetrans |
| `audioUrl` | string | yes | Input audio file URL (replaces prompt; ASR has no prompt). |
| `duration` | integer | yes | ⚠️ Input audio duration in seconds — drives billing. Default 5; always pass the real length or billing is badly underestimated. |
| `webhookUrl` | string | no | Completion webhook URL (optional). |

