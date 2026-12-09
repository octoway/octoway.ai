# Changelog

## 0.1.0 (unreleased)

First version of the SDKs. Nothing is published yet.

- **Spec**: `spec/openapi.json` exported from the public docs configuration (129 capabilities, no prices).
- **Node.js** (`node/`): client, chat (completions, messages, responses, streaming), model catalog, generic task API, 129 generated capabilities, typed errors, retries, task polling. ESM + CJS. 45 tests.
- **Python** (`python/`): the same surface, blocking `Octoway` and asyncio `AsyncOctoway`, `httpx` only. Python 3.9+. 54 tests, `mypy --strict` clean.
- **Java** (`java/`): the same surface with typed request builders, OkHttp and Jackson. Java 8+. 45 tests.
- **Docs**: getting started, tasks, errors, generated reference pages, `llms.txt`, `llms-full.txt`, examples.
- **HappyWan**: `client.video.happywan` (`text_to_video`, `image_to_video`, `reference_to_video`; models `happywan-1.0`, `happywan-1.0-prime`), with reference images, videos and audio.
- **Paths**: all task endpoints use the `/api/octoway/` prefix (`POST /api/octoway/generator/{model}`, `GET /api/octoway/info/{model}`); the old `/api/cqt/` prefix is gone with no alias.
- **License**: MIT (`LICENSE` at the root and in each package).
- Fixed a fixed-value `task` field (Suno) that was shown as a required argument although the SDK sets it itself.
