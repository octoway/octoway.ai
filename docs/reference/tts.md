<!-- GENERATED FILE — do not edit by hand. Regenerate with `node scripts/gen/index.mjs docs`. -->
# Text to speech

1 capability. Every method is available in the Node, Python and Java SDKs with the same name (`camelCase` in Node and Java, `snake_case` in Python). Asynchronous capabilities also have `submit` (returns a task) next to `run`. See [Tasks](../tasks.md) for how waiting works.

### Text to speech

`POST /v1/tts` — synchronous; `run` returns the result directly.

| Language | Call |
| --- | --- |
| Node | `client.tts.synthesize.run({ ... })` |
| Python | `client.tts.synthesize.run(...)` |
| Java | `client.tts().synthesize().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `text` | string | no | Text to synthesize (long text is auto-segmented and stitched); up to ~256KB. Mutually exclusive with segments |
| `segments` | any[] | no | Per-sentence rate / pitch / volume — see “Per-sentence control”. Mutually exclusive with text, max 200 segments |
| `voice` | string | no | Voice — use a shortName from GET /v1/tts/voices; if set it must be a supported voice |
| `format` | string | no | Output format: mp3 (default) / mp3-high / webm (web playback, max 2000 chars per request) — see “Output formats” |
| `rate` | string | no | Rate: x-slow / slow / medium / fast / x-fast / default, or percentage +40% / -20%, or a multiplier like 1.0 |
| `pitch` | string | no | Pitch: x-low ~ x-high / default, or a signed offset +2st / -5Hz / +10%, or an absolute value like 150Hz |
| `volume` | string | no | Volume: silent / x-soft / soft / medium / loud / x-loud / default, or +20% / +6dB / 0–100 |
| `subtitle` | boolean | no | Also return an SRT subtitle strictly aligned to the audio — see “Subtitles”. No extra charge |
| `model` | string | no | Omit (or edge) for the default channel described in this table; set a Qwen model id to switch — its params are in the “Qwen models” tab. Case-sensitive |

