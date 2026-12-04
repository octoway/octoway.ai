# Changelog

## 0.1.0 (unreleased)

First version of the SDKs. Nothing is published yet.

- **Spec**: `spec/openapi.json` exported from the public docs configuration (126 capabilities, no prices).
- **Node.js** (`node/`): client, chat (completions, messages, responses, streaming), model catalog, generic task API, 126 generated capabilities, typed errors, retries, task polling. ESM + CJS. 45 tests.
- **Python** (`python/`): the same surface, blocking `Octoway` and asyncio `AsyncOctoway`, `httpx` only. Python 3.9+. 54 tests, `mypy --strict` clean.
- **Java** (`java/`): the same surface with typed request builders, OkHttp and Jackson. Java 8+. 45 tests.
- **Docs**: getting started, tasks, errors, generated reference pages, `llms.txt`, `llms-full.txt`, examples.
- Fixed a fixed-value `task` field (Suno) that was shown as a required argument although the SDK sets it itself.
