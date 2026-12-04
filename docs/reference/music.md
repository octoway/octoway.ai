<!-- GENERATED FILE — do not edit by hand. Regenerate with `node scripts/gen/index.mjs docs`. -->
# Music generation

39 capabilities. Every method is available in the Node, Python and Java SDKs with the same name (`camelCase` in Node and Java, `snake_case` in Python). Asynchronous capabilities also have `submit` (returns a task) next to `run`. See [Tasks](../tasks.md) for how waiting works.

## elevenlabs

### ElevenLabs SFX — Generate Sound Effect

`POST /api/octoway/generator/elevenlabs` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.elevenlabs.soundEffect.run({ ... })` |
| Python | `client.music.elevenlabs.sound_effect.run(...)` |
| Java | `client.music().elevenlabs().soundEffect().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Sub-model: elevenlabs-sound-v2 |
| `prompt` | string | yes | Sound effect description |
| `duration` | integer | no | Duration (sec) 1-30, default 5 |

## lyria

### Lyria Music — Generate Music

`POST /api/octoway/generator/lyria` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.lyria.music.run({ ... })` |
| Python | `client.music.lyria.music.run(...)` |
| Java | `client.music().lyria().music().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Sub-model: lyria-3.0-clip / lyria-3.0-pro |
| `prompt` | string | yes | Style / mood / instruments (optional when lyrics is given) |
| `lyrics` | string | no | Lyrics (optional); [verse] / [chorus] section tags supported |

## minimax-music

### MiniMax Music — Generate Music

`POST /api/octoway/generator/minimax-music` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.minimaxMusic.music.run({ ... })` |
| Python | `client.music.minimax_music.music.run(...)` |
| Java | `client.music().minimaxMusic().music().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Sub-model: minimax-music-3.0 / minimax-music-2.6 / minimax-music-2.5 / minimax-music-2.0 |
| `prompt` | string | yes | Style / mood / instruments (optional when lyrics is given) |
| `lyrics` | string | no | Lyrics (optional); [verse] / [chorus] section tags supported |

## mureka

### Mureka Music — Generate Music

`POST /api/octoway/generator/mureka` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.mureka.music.run({ ... })` |
| Python | `client.music.mureka.music.run(...)` |
| Java | `client.music().mureka().music().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Sub-model: mureka-song-9 / mureka-song-8 |
| `prompt` | string | yes | Style / mood / instruments (optional when lyrics is given) |
| `lyrics` | string | yes | Lyrics (required; generation fails without lyrics); [verse] / [chorus] section tags supported |

## suno

### Suno — Add Instrumental

`POST /api/octoway/generator/suno` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.suno.addInstrumental.run({ ... })` |
| Python | `client.music.suno.add_instrumental.run(...)` |
| Java | `client.music().suno().addInstrumental().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Model version (v6 recommended) |
| `clipId` | string | yes | Source clip ID |
| `rangeStartS` | number | yes | Start second of the section |
| `rangeEndS` | number | yes | End second of the section |

### Suno — Add Vocals

`POST /api/octoway/generator/suno` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.suno.addVocals.run({ ... })` |
| Python | `client.music.suno.add_vocals.run(...)` |
| Java | `client.music().suno().addVocals().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Model version (v6 recommended) |
| `clipId` | string | yes | Source clip ID |
| `rangeStartS` | number | yes | Start second of the section |
| `rangeEndS` | number | yes | End second of the section |

### Suno — Adjust Speed

`POST /api/octoway/generator/suno` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.suno.adjustSpeed.run({ ... })` |
| Python | `client.music.suno.adjust_speed.run(...)` |
| Java | `client.music().suno().adjustSpeed().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `clipId` | string | yes | Source clip ID |
| `speedMultiplier` | number | yes | Speed multiplier, 0.25-4.0 (1.0 = original) |
| `keepPitch` | boolean | no | Keep original pitch (true recommended) |
| `title` | string | no | New title (optional) |

### Suno — Crop

`POST /api/octoway/generator/suno` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.suno.audioCrop.run({ ... })` |
| Python | `client.music.suno.audio_crop.run(...)` |
| Java | `client.music().suno().audioCrop().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `clipId` | string | yes | Source clip ID |
| `cropStartS` | number | yes | Crop start second |
| `cropEndS` | number | yes | Crop end second |
| `isCropRemove` | boolean | no | false = keep selection (default) / true = remove selection |

### Suno — Fade In / Out

`POST /api/octoway/generator/suno` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.suno.audioFade.run({ ... })` |
| Python | `client.music.suno.audio_fade.run(...)` |
| Java | `client.music().suno().audioFade().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `clipId` | string | yes | Source clip ID |
| `fadeInTime` | number | no | Fade-in end time (seconds); either this or fadeOutTime |
| `fadeOutTime` | number | no | Fade-out start time (seconds); either this or fadeInTime |
| `title` | string | no | Title after the op (optional) |

### Suno — Cover

`POST /api/octoway/generator/suno` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.suno.cover.run({ ... })` |
| Python | `client.music.suno.cover.run(...)` |
| Java | `client.music().suno().cover().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Model version (v6 recommended) |
| `clipId` | string | yes | ID of the clip to cover |
| `customMode` | boolean | no | Custom mode: when true, prompt is exact lyrics; when false, a style description |
| `prompt` | string | no | Style / rework description, e.g. "make it a female reggae voice" |
| `tags` | string | no | Target style tags, e.g. Hip-Hop/Rap, Happy |
| `title` | string | no | Song title |
| `vocalGender` | `m` \| `f` | no | Vocal gender: m (male) / f (female) |
| `makeInstrumental` | boolean | no | Instrumental only (no vocals), default false |
| `styleWeight` | number | no | Style weight; higher sticks closer to tags |
| `audioWeight` | number | no | Original-audio influence weight (for audio-based tasks) |
| `weirdnessConstraint` | number | no | Creativity / weirdness; higher is bolder |
| `personaId` | string | no | Voice persona ID (sing with a persona) |
| `artistClipId` | string | no | Reference clip ID for style |

### Suno — Create New Music

`POST /api/octoway/generator/suno` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.suno.create.run({ ... })` |
| Python | `client.music.suno.create.run(...)` |
| Java | `client.music().suno().create().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Model version: v6 (v6 Pro — strongest and most balanced, recommended default) / v6-mini (lighter, less resource-hungry) / v6-wild (better for experimental, wilder styles). Legacy v55 / v50 / v45+ / v45 / v45-lite / v40 are still accepted but always run as v6 Pro; to use mini / wild you must pass v6-mini / v6-wild explicitly. |
| `prompt` | string | no | Style description, or exact lyrics in custom mode |
| `tags` | string | no | Style tags, e.g. Pop, Upbeat |
| `title` | string | no | Song title |
| `customMode` | boolean | no | Custom mode: when true, prompt is exact lyrics; when false, a style description |
| `negativeTags` | string \| any[] | no | Style tags to exclude |
| `vocalGender` | `m` \| `f` | no | Vocal gender: m (male) / f (female) |
| `makeInstrumental` | boolean | no | Instrumental only (no vocals), default false |
| `styleWeight` | number | no | Style weight; higher sticks closer to tags |
| `audioWeight` | number | no | Original-audio influence weight (for audio-based tasks) |
| `weirdnessConstraint` | number | no | Creativity / weirdness; higher is bolder |
| `personaId` | string | no | Voice persona ID (sing with a persona) |
| `artistClipId` | string | no | Reference clip ID for style |

### Suno — Custom Model

`POST /api/octoway/generator/suno` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.suno.customModel.run({ ... })` |
| Python | `client.music.suno.custom_model.run(...)` |
| Java | `client.music().suno().customModel().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `audioUrl` | string[] | yes | Array of training audio URLs (>=6 downloadable links) |
| `name` | string | yes | Custom model name |

### Suno — Song Download

`POST /api/octoway/v2/suno/download` — synchronous; `run` returns the result directly.

| Language | Call |
| --- | --- |
| Node | `client.music.suno.download.run({ ... })` |
| Python | `client.music.suno.download.run(...)` |
| Java | `client.music().suno().download().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `clipId` | string | no | Song clip ID. Exactly one of clipId / url / taskId is required (if several are sent, priority is clipId > url > taskId) |
| `url` | string | no | Suno song page URL, e.g. https://suno.com/song/<clipId>; the ID is extracted automatically (one of the three) |
| `taskId` | string | no | One of your suno task IDs (the one returned on submit and used with GET /api/octoway/info/suno?id=); the clip ID is resolved from that task automatically (one of the three). If the task result is queryable, it is downloadable — ownership is not checked here either. For export tasks (mp4 / wav / timeline / downbeats) that have no clip list, the clip ID submitted with the task is used |
| `clipIndex` | number | no | Used with taskId: a generation task usually yields 2 songs — pick which one (0-based, default 0). One call downloads one song; if out of range, the error tells you how many songs the task actually has |

### Suno — Export MP4 / WAV / Timeline / Downbeats

`POST /api/octoway/generator/suno` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.suno.export.run({ ... })` |
| Python | `client.music.suno.export.run(...)` |
| Java | `client.music().suno().export().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `clipId` | string | yes | Source clip ID |

### Suno — Extend Song

`POST /api/octoway/generator/suno` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.suno.extend.run({ ... })` |
| Python | `client.music.suno.extend.run(...)` |
| Java | `client.music().suno().extend().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Model version (v6 recommended) |
| `clipId` | string | yes | ID of the clip to extend |
| `continueAt` | number | no | Second to continue from |
| `styleWeight` | number | no | Style weight; higher sticks closer to tags |
| `audioWeight` | number | no | Original-audio influence weight (for audio-based tasks) |
| `weirdnessConstraint` | number | no | Creativity / weirdness; higher is bolder |
| `personaId` | string | no | Voice persona ID (sing with a persona) |
| `artistClipId` | string | no | Reference clip ID for style |

### Suno — Get Instrument Stems (MIDI)

`POST /api/octoway/generator/suno` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.suno.genStemAll.run({ ... })` |
| Python | `client.music.suno.gen_stem_all.run(...)` |
| Java | `client.music().suno().genStemAll().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `clipId` | string | yes | ID of the song clip to split |

### Suno — Vocal + Instrumental Split

`POST /api/octoway/generator/suno` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.suno.genStemTwo.run({ ... })` |
| Python | `client.music.suno.gen_stem_two.run(...)` |
| Java | `client.music().suno().genStemTwo().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `clipId` | string | yes | ID of the song clip to split |

### Suno — Cover Image

`POST /api/octoway/generator/suno` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.suno.imageGenerate.run({ ... })` |
| Python | `client.music.suno.image_generate.run(...)` |
| Java | `client.music().suno().imageGenerate().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `prompt` | string | yes | Cover image description |
| `imageGenCategory` | string | no | basic (default, 2) / advanced (80) |

### Suno — Generate from Inspiration

`POST /api/octoway/generator/suno` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.suno.inspiration.run({ ... })` |
| Python | `client.music.suno.inspiration.run(...)` |
| Java | `client.music().suno().inspiration().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Model version (v6 recommended) |
| `playlistId` | string | yes | Inspiration playlist ID (from playlist_create) |
| `prompt` | string | no | Optional extra style description |
| `personaId` | string | no | Vox Persona mode (optional): with artistClipId + personaStyle="vox" to sing with a voice persona |
| `styleWeight` | number | no | Style weight; higher sticks closer to tags |
| `audioWeight` | number | no | Original-audio influence weight (for audio-based tasks) |
| `weirdnessConstraint` | number | no | Creativity / weirdness; higher is bolder |
| `artistClipId` | string | no | Reference clip ID for style |

### Suno — Generate Lyrics

`POST /api/octoway/generator/suno` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.suno.lyrics.run({ ... })` |
| Python | `client.music.suno.lyrics.run(...)` |
| Java | `client.music().suno().lyrics().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `prompt` | string | yes | Lyric theme description |

### Suno — Mashup Two Songs

`POST /api/octoway/generator/suno` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.suno.mashup.run({ ... })` |
| Python | `client.music.suno.mashup.run(...)` |
| Java | `client.music().suno().mashup().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Model version (v6 recommended) |
| `mashupClipIds` | any[] | yes | The two clip IDs to mash up (exactly 2) |

### Suno — Merge Two Lyrics

`POST /api/octoway/generator/suno` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.suno.mashupLyrics.run({ ... })` |
| Python | `client.music.suno.mashup_lyrics.run(...)` |
| Java | `client.music().suno().mashupLyrics().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `lyricsA` | string | yes | First lyrics text |
| `lyricsB` | string | yes | Second lyrics text |

### Suno — MIDI Download

`POST /api/octoway/generator/suno` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.suno.midi.run({ ... })` |
| Python | `client.music.suno.midi.run(...)` |
| Java | `client.music().suno().midi().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `clipId` | string | yes | Must be a clipId returned by gen_stem_all on your own account |

### Suno — Voice Persona

`POST /api/octoway/generator/suno` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.suno.persona.run({ ... })` |
| Python | `client.music.suno.persona.run(...)` |
| Java | `client.music().suno().persona().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `clipId` | string | yes | Source clip ID providing the voice |
| `name` | string | yes | Persona name |
| `description` | string | no | Persona description, e.g. "soulful R&B voice" |
| `is_public` | boolean | no | Whether the persona is public, default false |
| `persona_type` | string | no | Persona type, e.g. vox (voice) |
| `vox_audio_id` | string | no | Vox audio ID (source for extracting the voice) |
| `vocal_start_s` | number | no | Vocal segment start (seconds) |
| `vocal_end_s` | number | no | Vocal segment end (seconds) |
| `user_input_styles` | string | no | Style description, e.g. "soulful vocals, R&B, smooth harmonies" |

### Suno — Create Inspiration Playlist

`POST /api/octoway/generator/suno` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.suno.playlistCreate.run({ ... })` |
| Python | `client.music.suno.playlist_create.run(...)` |
| Java | `client.music().suno().playlistCreate().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `clipIds` | any[] | yes | Inspiration clip IDs (1-4, same account; used as account anchor) |
| `name` | string | no | Playlist name, default "Untitled" |

### Suno — Remaster

`POST /api/octoway/generator/suno` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.suno.remaster.run({ ... })` |
| Python | `client.music.suno.remaster.run(...)` |
| Java | `client.music().suno().remaster().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `clipId` | string | yes | ID of the clip to remaster |
| `modelName` | string | yes | chirp-carp (V5, recommended) / chirp-bass (V4.5+) |

### Suno — Replace & Auto-merge

`POST /api/octoway/generator/suno` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.suno.replaceAuto.run({ ... })` |
| Python | `client.music.suno.replace_auto.run(...)` |
| Java | `client.music().suno().replaceAuto().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `taskId` | string | yes | Task ID the source song belongs to — source: the taskId returned by the prior generation task (that response’s data.id) |
| `clipId` | string | yes | Source song clip ID to edit — source: a song id from that taskId’s result (becomes this edit’s edit_session_id) |
| `rangeStartS` | number | yes | Start second of the section to replace — source: chosen by you, must fall within the source track |
| `rangeEndS` | number | yes | End second of the section to replace — source: chosen by you, must be greater than rangeStartS |
| `infillLyrics` | string | yes | New lyrics for the replaced section — source: your input (echoed to result concat_history.infill_lyrics) |
| `tags` | string | no | Style tags — source: your input, shapes the replaced section’s style (written to result metadata.tags) |
| `title` | string | no | New song title — source: your input (echoed in data.param.title; the finished song.title may keep the original name) |
| `infillType` | string | no | smart (default, smart stitching) / classic / fixed — source: your choice |

### Suno — Merge Clips

`POST /api/octoway/generator/suno` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.suno.replaceMerge.run({ ... })` |
| Python | `client.music.suno.replace_merge.run(...)` |
| Java | `client.music().suno().replaceMerge().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `clipId` | string | yes | Clip ID to merge |
| `editSessionId` | string | yes | Edit session ID (from a replace_section task) |

### Suno — Replace Section

`POST /api/octoway/generator/suno` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.suno.replaceSection.run({ ... })` |
| Python | `client.music.suno.replace_section.run(...)` |
| Java | `client.music().suno().replaceSection().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `taskId` | string | yes | Task ID the source song belongs to |
| `clipId` | string | yes | Source song clip ID |
| `rangeStartS` | number | yes | Start second of the section to replace |
| `rangeEndS` | number | yes | End second of the section to replace |
| `infillLyrics` | string | yes | New lyrics for the replaced section |
| `tags` | string | no | Style tags |
| `title` | string | no | Song title |
| `infillType` | string | no | smart (default) / classic / fixed |

### Suno — Sample

`POST /api/octoway/generator/suno` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.suno.sample.run({ ... })` |
| Python | `client.music.suno.sample.run(...)` |
| Java | `client.music().suno().sample().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Model version (v6 recommended) |
| `clipId` | string | yes | Source clip ID |
| `rangeStartS` | number | yes | Sample start second |
| `rangeEndS` | number | yes | Sample end second |
| `styleWeight` | number | no | Style weight; higher sticks closer to tags |
| `audioWeight` | number | no | Original-audio influence weight (for audio-based tasks) |
| `weirdnessConstraint` | number | no | Creativity / weirdness; higher is bolder |
| `personaId` | string | no | Voice persona ID (sing with a persona) |
| `artistClipId` | string | no | Reference clip ID for style |

### Suno — Generate Sound Effect

`POST /api/octoway/generator/suno` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.suno.sound.run({ ... })` |
| Python | `client.music.suno.sound.run(...)` |
| Java | `client.music().suno().sound().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Model version (v6 recommended) |
| `sound` | object | yes | Sound object with sub-fields description / type / key / bpm (see below) |

### Suno — Upload Audio

`POST /api/octoway/generator/suno` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.suno.upload.run({ ... })` |
| Python | `client.music.suno.upload.run(...)` |
| Java | `client.music().suno().upload().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `audioUrl` | string | yes | Downloadable audio URL |

### Suno — Cover Uploaded Audio

`POST /api/octoway/generator/suno` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.suno.uploadCover.run({ ... })` |
| Python | `client.music.suno.upload_cover.run(...)` |
| Java | `client.music().suno().uploadCover().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Model version (v6 recommended) |
| `audioUrl` | string | yes | Downloadable URL of your uploaded audio |
| `customMode` | boolean | no | Custom mode: when true, prompt is exact lyrics; when false, a style description |
| `prompt` | string | no | Style / rework description, e.g. "make it a female reggae voice" |
| `tags` | string | no | Target style tags, e.g. Hip-Hop/Rap, Happy |
| `title` | string | no | Song title |
| `vocalGender` | `m` \| `f` | no | Vocal gender: m (male) / f (female) |
| `makeInstrumental` | boolean | no | Instrumental only (no vocals), default false |
| `styleWeight` | number | no | Style weight; higher sticks closer to tags |
| `audioWeight` | number | no | Original-audio influence weight (for audio-based tasks) |
| `weirdnessConstraint` | number | no | Creativity / weirdness; higher is bolder |
| `personaId` | string | no | Voice persona ID (sing with a persona) |
| `artistClipId` | string | no | Reference clip ID for style |

### Suno — Extend Uploaded Audio

`POST /api/octoway/generator/suno` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.suno.uploadExtend.run({ ... })` |
| Python | `client.music.suno.upload_extend.run(...)` |
| Java | `client.music().suno().uploadExtend().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Model version (v6 recommended) |
| `audioUrl` | string | yes | Downloadable URL of your uploaded audio |
| `continueAt` | number | no | Second in the uploaded audio to continue from |
| `customMode` | boolean | no | Custom mode: when true, prompt is exact lyrics; when false, a style description |
| `prompt` | string | no | Style description or lyrics (depends on customMode) |
| `tags` | string | no | Style tags, e.g. Happy, Party |
| `negativeTags` | string \| any[] | no | Style tags to exclude |
| `title` | string | no | Song title |
| `makeInstrumental` | boolean | no | Instrumental only (no vocals), default false |
| `styleWeight` | number | no | Style weight; higher sticks closer to tags |
| `audioWeight` | number | no | Original-audio influence weight (for audio-based tasks) |
| `weirdnessConstraint` | number | no | Creativity / weirdness; higher is bolder |
| `personaId` | string | no | Voice persona ID (sing with a persona) |
| `artistClipId` | string | no | Reference clip ID for style |

### Suno — Enhance Tags

`POST /api/octoway/generator/suno` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.suno.upsampleTags.run({ ... })` |
| Python | `client.music.suno.upsample_tags.run(...)` |
| Java | `client.music().suno().upsampleTags().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `prompt` | string | yes | Style tags/description to enhance |

### Suno — Reuse Style with New Lyrics

`POST /api/octoway/generator/suno` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.suno.useStylesLyrics.run({ ... })` |
| Python | `client.music.suno.use_styles_lyrics.run(...)` |
| Java | `client.music().suno().useStylesLyrics().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `model` | string | yes | Model version (v6 recommended) |
| `clipId` | string | yes | Source clip ID providing the style |
| `prompt` | string | yes | New lyrics |
| `styleWeight` | number | no | Style weight; higher sticks closer to tags |
| `audioWeight` | number | no | Original-audio influence weight (for audio-based tasks) |
| `weirdnessConstraint` | number | no | Creativity / weirdness; higher is bolder |
| `personaId` | string | no | Voice persona ID (sing with a persona) |
| `artistClipId` | string | no | Reference clip ID for style |

### Suno — Standalone Video

`POST /api/octoway/generator/suno` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.suno.videoStandalone.run({ ... })` |
| Python | `client.music.suno.video_standalone.run(...)` |
| Java | `client.music().suno().videoStandalone().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `prompt` | string | yes | Video scene description |
| `duration` | integer | no | Duration (sec), 5-30, default 5 |

### Suno — Voice Persona ②: Complete

`POST /api/octoway/generator/suno` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.suno.voicePersonaComplete.run({ ... })` |
| Python | `client.music.suno.voice_persona_complete.run(...)` |
| Java | `client.music().suno().voicePersonaComplete().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `taskId` | string | yes | Session taskId returned by voicePersona_init |
| `verificationAudioUrl` | string | yes | URL of the recording reading the verification phrase |
| `name` | string | yes | Persona name |
| `description` | string | no | Persona description (optional) |
| `isPublic` | boolean | no | Whether the persona is public, default false |

### Suno — Voice Persona ①: Init

`POST /api/octoway/generator/suno` — asynchronous (submit, then poll); `run` submits a task and polls until it ends.

| Language | Call |
| --- | --- |
| Node | `client.music.suno.voicePersonaInit.run({ ... })` |
| Python | `client.music.suno.voice_persona_init.run(...)` |
| Java | `client.music().suno().voicePersonaInit().run(Request.builder()...build())` |

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `voiceAudioUrl` | string | yes | Downloadable URL of your voice audio (WAV/MP3) |
| `language` | string | yes | Verification-phrase language: zh/en/ja/ko/es/fr/de/pt/ru/hi |
| `vocalStartS` | number | no | Vocal extraction start second, default 0 |
| `vocalEndS` | number | no | Vocal extraction end second, default auto-detected |

