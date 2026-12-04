// GENERATED FILE — do not edit by hand. Regenerate with `node scripts/gen/index.mjs` after updating spec/openapi.json.
// Source: spec/openapi.json
package ai.octoway.api;

import ai.octoway.Upload;
import ai.octoway.internal.Descriptor;
import ai.octoway.internal.DirectCapability;
import ai.octoway.internal.HttpCore;
import ai.octoway.internal.RequestParams;
import ai.octoway.internal.TaskCapability;
import java.util.Arrays;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

/** <code>client.music()</code>: generated from the spec. */
@SuppressWarnings({"unused", "rawtypes"})
public final class MusicApi {
    private final ElevenlabsNs elevenlabs;
    private final LyriaNs lyria;
    private final MinimaxMusicNs minimaxMusic;
    private final MurekaNs mureka;
    private final SunoNs suno;

    /** Created by the client; not meant to be called directly. */
    public MusicApi(HttpCore http) {
        this.elevenlabs = new ElevenlabsNs(http);
        this.lyria = new LyriaNs(http);
        this.minimaxMusic = new MinimaxMusicNs(http);
        this.mureka = new MurekaNs(http);
        this.suno = new SunoNs(http);
    }

    public ElevenlabsNs elevenlabs() {
        return elevenlabs;
    }

    public LyriaNs lyria() {
        return lyria;
    }

    public MinimaxMusicNs minimaxMusic() {
        return minimaxMusic;
    }

    public MurekaNs mureka() {
        return mureka;
    }

    public SunoNs suno() {
        return suno;
    }

    /**
     * ElevenLabs SFX — Generate Sound Effect.
     *
     * <p><code>POST /api/octoway/generator/elevenlabs</code>
     */
    public static final class ElevenlabsSoundEffect extends TaskCapability<ElevenlabsSoundEffect.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("elevenlabs/sound-effect", "POST", "/api/octoway/generator/elevenlabs").queryPath("/api/octoway/info/elevenlabs?id={id}");

        ElevenlabsSoundEffect(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** Sub-model: elevenlabs-sound-v2 Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Sound effect description Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Duration (sec) 1-30, default 5 */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "elevenlabs/sound-effect", "model", "prompt");
                    return new Request(values);
                }
            }
        }
    }

    public static final class ElevenlabsNs {
        private final ElevenlabsSoundEffect soundEffect;

        ElevenlabsNs(HttpCore http) {
            this.soundEffect = new ElevenlabsSoundEffect(http);
        }

        public ElevenlabsSoundEffect soundEffect() {
            return soundEffect;
        }
    }

    /**
     * Lyria Music — Generate Music.
     *
     * <p><code>POST /api/octoway/generator/lyria</code>
     */
    public static final class LyriaMusic extends TaskCapability<LyriaMusic.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("lyria/music", "POST", "/api/octoway/generator/lyria").queryPath("/api/octoway/info/lyria?id={id}");

        LyriaMusic(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** Sub-model: lyria-3.0-clip / lyria-3.0-pro Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Style / mood / instruments (optional when lyrics is given) Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Lyrics (optional); [verse] / [chorus] section tags supported */
                public Builder lyrics(String value) {
                    if (value != null) {
                        values.put("lyrics", value);
                    }
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "lyria/music", "model", "prompt");
                    return new Request(values);
                }
            }
        }
    }

    public static final class LyriaNs {
        private final LyriaMusic music;

        LyriaNs(HttpCore http) {
            this.music = new LyriaMusic(http);
        }

        public LyriaMusic music() {
            return music;
        }
    }

    /**
     * MiniMax Music — Generate Music.
     *
     * <p><code>POST /api/octoway/generator/minimax-music</code>
     */
    public static final class MinimaxMusicMusic extends TaskCapability<MinimaxMusicMusic.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("minimax-music/music", "POST", "/api/octoway/generator/minimax-music").queryPath("/api/octoway/info/minimax-music?id={id}");

        MinimaxMusicMusic(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** Sub-model: minimax-music-3.0 / minimax-music-2.6 / minimax-music-2.5 / minimax-music-2.0 Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Style / mood / instruments (optional when lyrics is given) Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Lyrics (optional); [verse] / [chorus] section tags supported */
                public Builder lyrics(String value) {
                    if (value != null) {
                        values.put("lyrics", value);
                    }
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "minimax-music/music", "model", "prompt");
                    return new Request(values);
                }
            }
        }
    }

    public static final class MinimaxMusicNs {
        private final MinimaxMusicMusic music;

        MinimaxMusicNs(HttpCore http) {
            this.music = new MinimaxMusicMusic(http);
        }

        public MinimaxMusicMusic music() {
            return music;
        }
    }

    /**
     * Mureka Music — Generate Music.
     *
     * <p><code>POST /api/octoway/generator/mureka</code>
     */
    public static final class MurekaMusic extends TaskCapability<MurekaMusic.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("mureka/music", "POST", "/api/octoway/generator/mureka").queryPath("/api/octoway/info/mureka?id={id}");

        MurekaMusic(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** Sub-model: mureka-song-9 / mureka-song-8 Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Style / mood / instruments (optional when lyrics is given) Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Lyrics (required; generation fails without lyrics); [verse] / [chorus] section tags supported Required. */
                public Builder lyrics(String value) {
                    if (value != null) {
                        values.put("lyrics", value);
                    }
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "mureka/music", "model", "prompt", "lyrics");
                    return new Request(values);
                }
            }
        }
    }

    public static final class MurekaNs {
        private final MurekaMusic music;

        MurekaNs(HttpCore http) {
            this.music = new MurekaMusic(http);
        }

        public MurekaMusic music() {
            return music;
        }
    }

    /**
     * Suno — Add Instrumental.
     *
     * <p><code>POST /api/octoway/generator/suno</code>
     */
    public static final class SunoAddInstrumental extends TaskCapability<SunoAddInstrumental.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("suno/add-instrumental", "POST", "/api/octoway/generator/suno").queryPath("/api/octoway/info/suno?id={id}").task("add_instrumental");

        SunoAddInstrumental(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** Model version (v6 recommended) Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Source clip ID Required. */
                public Builder clipId(String value) {
                    if (value != null) {
                        values.put("clipId", value);
                    }
                    return this;
                }

                /** Start second of the section Required. */
                public Builder rangeStartS(double value) {
                    values.put("rangeStartS", value);
                    return this;
                }

                /** End second of the section Required. */
                public Builder rangeEndS(double value) {
                    values.put("rangeEndS", value);
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "suno/add-instrumental", "model", "clipId", "rangeStartS", "rangeEndS");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Suno — Add Vocals.
     *
     * <p><code>POST /api/octoway/generator/suno</code>
     */
    public static final class SunoAddVocals extends TaskCapability<SunoAddVocals.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("suno/add-vocals", "POST", "/api/octoway/generator/suno").queryPath("/api/octoway/info/suno?id={id}").task("add_vocals");

        SunoAddVocals(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** Model version (v6 recommended) Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Source clip ID Required. */
                public Builder clipId(String value) {
                    if (value != null) {
                        values.put("clipId", value);
                    }
                    return this;
                }

                /** Start second of the section Required. */
                public Builder rangeStartS(double value) {
                    values.put("rangeStartS", value);
                    return this;
                }

                /** End second of the section Required. */
                public Builder rangeEndS(double value) {
                    values.put("rangeEndS", value);
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "suno/add-vocals", "model", "clipId", "rangeStartS", "rangeEndS");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Suno — Adjust Speed.
     *
     * <p><code>POST /api/octoway/generator/suno</code>
     */
    public static final class SunoAdjustSpeed extends TaskCapability<SunoAdjustSpeed.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("suno/adjust-speed", "POST", "/api/octoway/generator/suno").queryPath("/api/octoway/info/suno?id={id}").task("adjustSpeed");

        SunoAdjustSpeed(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** Source clip ID Required. */
                public Builder clipId(String value) {
                    if (value != null) {
                        values.put("clipId", value);
                    }
                    return this;
                }

                /** Speed multiplier, 0.25-4.0 (1.0 = original) Required. */
                public Builder speedMultiplier(double value) {
                    values.put("speedMultiplier", value);
                    return this;
                }

                /** Keep original pitch (true recommended) */
                public Builder keepPitch(boolean value) {
                    values.put("keepPitch", value);
                    return this;
                }

                /** New title (optional) */
                public Builder title(String value) {
                    if (value != null) {
                        values.put("title", value);
                    }
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "suno/adjust-speed", "clipId", "speedMultiplier");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Suno — Crop.
     *
     * <p><code>POST /api/octoway/generator/suno</code>
     */
    public static final class SunoAudioCrop extends TaskCapability<SunoAudioCrop.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("suno/audio-crop", "POST", "/api/octoway/generator/suno").queryPath("/api/octoway/info/suno?id={id}").task("audioCrop");

        SunoAudioCrop(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** Source clip ID Required. */
                public Builder clipId(String value) {
                    if (value != null) {
                        values.put("clipId", value);
                    }
                    return this;
                }

                /** Crop start second Required. */
                public Builder cropStartS(double value) {
                    values.put("cropStartS", value);
                    return this;
                }

                /** Crop end second Required. */
                public Builder cropEndS(double value) {
                    values.put("cropEndS", value);
                    return this;
                }

                /** false = keep selection (default) / true = remove selection */
                public Builder isCropRemove(boolean value) {
                    values.put("isCropRemove", value);
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "suno/audio-crop", "clipId", "cropStartS", "cropEndS");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Suno — Fade In / Out.
     *
     * <p><code>POST /api/octoway/generator/suno</code>
     */
    public static final class SunoAudioFade extends TaskCapability<SunoAudioFade.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("suno/audio-fade", "POST", "/api/octoway/generator/suno").queryPath("/api/octoway/info/suno?id={id}").task("audioFade");

        SunoAudioFade(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** Source clip ID Required. */
                public Builder clipId(String value) {
                    if (value != null) {
                        values.put("clipId", value);
                    }
                    return this;
                }

                /** Fade-in end time (seconds); either this or fadeOutTime */
                public Builder fadeInTime(double value) {
                    values.put("fadeInTime", value);
                    return this;
                }

                /** Fade-out start time (seconds); either this or fadeInTime */
                public Builder fadeOutTime(double value) {
                    values.put("fadeOutTime", value);
                    return this;
                }

                /** Title after the op (optional) */
                public Builder title(String value) {
                    if (value != null) {
                        values.put("title", value);
                    }
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "suno/audio-fade", "clipId");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Suno — Cover.
     *
     * <p><code>POST /api/octoway/generator/suno</code>
     */
    public static final class SunoCover extends TaskCapability<SunoCover.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("suno/cover", "POST", "/api/octoway/generator/suno").queryPath("/api/octoway/info/suno?id={id}").task("cover");

        SunoCover(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** Model version (v6 recommended) Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** ID of the clip to cover Required. */
                public Builder clipId(String value) {
                    if (value != null) {
                        values.put("clipId", value);
                    }
                    return this;
                }

                /** Custom mode: when true, prompt is exact lyrics; when false, a style description */
                public Builder customMode(boolean value) {
                    values.put("customMode", value);
                    return this;
                }

                /** Style / rework description, e.g. "make it a female reggae voice" */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Target style tags, e.g. Hip-Hop/Rap, Happy */
                public Builder tags(String value) {
                    if (value != null) {
                        values.put("tags", value);
                    }
                    return this;
                }

                /** Song title */
                public Builder title(String value) {
                    if (value != null) {
                        values.put("title", value);
                    }
                    return this;
                }

                /** Vocal gender: m (male) / f (female) One of: m, f. */
                public Builder vocalGender(String value) {
                    if (value != null) {
                        values.put("vocalGender", value);
                    }
                    return this;
                }

                /** Instrumental only (no vocals), default false */
                public Builder makeInstrumental(boolean value) {
                    values.put("makeInstrumental", value);
                    return this;
                }

                /** Style weight; higher sticks closer to tags */
                public Builder styleWeight(double value) {
                    values.put("styleWeight", value);
                    return this;
                }

                /** Original-audio influence weight (for audio-based tasks) */
                public Builder audioWeight(double value) {
                    values.put("audioWeight", value);
                    return this;
                }

                /** Creativity / weirdness; higher is bolder */
                public Builder weirdnessConstraint(double value) {
                    values.put("weirdnessConstraint", value);
                    return this;
                }

                /** Voice persona ID (sing with a persona) */
                public Builder personaId(String value) {
                    if (value != null) {
                        values.put("personaId", value);
                    }
                    return this;
                }

                /** Reference clip ID for style */
                public Builder artistClipId(String value) {
                    if (value != null) {
                        values.put("artistClipId", value);
                    }
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "suno/cover", "model", "clipId");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Suno — Create New Music.
     *
     * <p><code>POST /api/octoway/generator/suno</code>
     */
    public static final class SunoCreate extends TaskCapability<SunoCreate.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("suno/create", "POST", "/api/octoway/generator/suno").queryPath("/api/octoway/info/suno?id={id}").task("create");

        SunoCreate(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** Model version: v6 (v6 Pro — strongest and most balanced, recommended default) / v6-mini (lighter, less resource-hungry) / v6-wild (better for experimental, wilder styles). Legacy v55 / v50 / v45+ / v45 / v45-lite / v40 are still accepted but always run as v6 Pro; to use mini / wild you must pass v6-mini / v6-wild explicitly. Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Style description, or exact lyrics in custom mode */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Style tags, e.g. Pop, Upbeat */
                public Builder tags(String value) {
                    if (value != null) {
                        values.put("tags", value);
                    }
                    return this;
                }

                /** Song title */
                public Builder title(String value) {
                    if (value != null) {
                        values.put("title", value);
                    }
                    return this;
                }

                /** Custom mode: when true, prompt is exact lyrics; when false, a style description */
                public Builder customMode(boolean value) {
                    values.put("customMode", value);
                    return this;
                }

                /** Style tags to exclude */
                public Builder negativeTags(Object value) {
                    if (value != null) {
                        values.put("negativeTags", value);
                    }
                    return this;
                }

                /** Vocal gender: m (male) / f (female) One of: m, f. */
                public Builder vocalGender(String value) {
                    if (value != null) {
                        values.put("vocalGender", value);
                    }
                    return this;
                }

                /** Instrumental only (no vocals), default false */
                public Builder makeInstrumental(boolean value) {
                    values.put("makeInstrumental", value);
                    return this;
                }

                /** Style weight; higher sticks closer to tags */
                public Builder styleWeight(double value) {
                    values.put("styleWeight", value);
                    return this;
                }

                /** Original-audio influence weight (for audio-based tasks) */
                public Builder audioWeight(double value) {
                    values.put("audioWeight", value);
                    return this;
                }

                /** Creativity / weirdness; higher is bolder */
                public Builder weirdnessConstraint(double value) {
                    values.put("weirdnessConstraint", value);
                    return this;
                }

                /** Voice persona ID (sing with a persona) */
                public Builder personaId(String value) {
                    if (value != null) {
                        values.put("personaId", value);
                    }
                    return this;
                }

                /** Reference clip ID for style */
                public Builder artistClipId(String value) {
                    if (value != null) {
                        values.put("artistClipId", value);
                    }
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "suno/create", "model");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Suno — Custom Model.
     *
     * <p><code>POST /api/octoway/generator/suno</code>
     */
    public static final class SunoCustomModel extends TaskCapability<SunoCustomModel.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("suno/custom-model", "POST", "/api/octoway/generator/suno").queryPath("/api/octoway/info/suno?id={id}").task("customModel");

        SunoCustomModel(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** Array of training audio URLs (&gt;=6 downloadable links) Required. */
                public Builder audioUrl(List<?> value) {
                    if (value != null) {
                        values.put("audioUrl", value);
                    }
                    return this;
                }

                /** Custom model name Required. */
                public Builder name(String value) {
                    if (value != null) {
                        values.put("name", value);
                    }
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "suno/custom-model", "audioUrl", "name");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Suno — Song Download.
     *
     * <p><code>POST /api/octoway/v2/suno/download</code>
     */
    public static final class SunoDownload extends DirectCapability<SunoDownload.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("suno/download", "POST", "/api/octoway/v2/suno/download").task("download");

        SunoDownload(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** Song clip ID. Exactly one of clipId / url / taskId is required (if several are sent, priority is clipId &gt; url &gt; taskId) */
                public Builder clipId(String value) {
                    if (value != null) {
                        values.put("clipId", value);
                    }
                    return this;
                }

                /** Suno song page URL, e.g. https://suno.com/song/&lt;clipId&gt;; the ID is extracted automatically (one of the three) */
                public Builder url(String value) {
                    if (value != null) {
                        values.put("url", value);
                    }
                    return this;
                }

                /** One of your suno task IDs (the one returned on submit and used with GET /api/octoway/info/suno?id=); the clip ID is resolved from that task automatically (one of the three). If the task result is queryable, it is downloadable — ownership is not checked here either. For export tasks (mp4 / wav / timeline / downbeats) that have no clip list, the clip ID submitted with the task is used */
                public Builder taskId(String value) {
                    if (value != null) {
                        values.put("taskId", value);
                    }
                    return this;
                }

                /** Used with taskId: a generation task usually yields 2 songs — pick which one (0-based, default 0). One call downloads one song; if out of range, the error tells you how many songs the task actually has */
                public Builder clipIndex(double value) {
                    values.put("clipIndex", value);
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Suno — Export MP4 / WAV / Timeline / Downbeats.
     *
     * <p><code>POST /api/octoway/generator/suno</code>
     */
    public static final class SunoExport extends TaskCapability<SunoExport.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("suno/export", "POST", "/api/octoway/generator/suno").queryPath("/api/octoway/info/suno?id={id}").task("mp4");

        SunoExport(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** Source clip ID Required. */
                public Builder clipId(String value) {
                    if (value != null) {
                        values.put("clipId", value);
                    }
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "suno/export", "clipId");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Suno — Extend Song.
     *
     * <p><code>POST /api/octoway/generator/suno</code>
     */
    public static final class SunoExtend extends TaskCapability<SunoExtend.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("suno/extend", "POST", "/api/octoway/generator/suno").queryPath("/api/octoway/info/suno?id={id}").task("extend");

        SunoExtend(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** Model version (v6 recommended) Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** ID of the clip to extend Required. */
                public Builder clipId(String value) {
                    if (value != null) {
                        values.put("clipId", value);
                    }
                    return this;
                }

                /** Second to continue from */
                public Builder continueAt(double value) {
                    values.put("continueAt", value);
                    return this;
                }

                /** Style weight; higher sticks closer to tags */
                public Builder styleWeight(double value) {
                    values.put("styleWeight", value);
                    return this;
                }

                /** Original-audio influence weight (for audio-based tasks) */
                public Builder audioWeight(double value) {
                    values.put("audioWeight", value);
                    return this;
                }

                /** Creativity / weirdness; higher is bolder */
                public Builder weirdnessConstraint(double value) {
                    values.put("weirdnessConstraint", value);
                    return this;
                }

                /** Voice persona ID (sing with a persona) */
                public Builder personaId(String value) {
                    if (value != null) {
                        values.put("personaId", value);
                    }
                    return this;
                }

                /** Reference clip ID for style */
                public Builder artistClipId(String value) {
                    if (value != null) {
                        values.put("artistClipId", value);
                    }
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "suno/extend", "model", "clipId");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Suno — Get Instrument Stems (MIDI).
     *
     * <p><code>POST /api/octoway/generator/suno</code>
     */
    public static final class SunoGenStemAll extends TaskCapability<SunoGenStemAll.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("suno/gen-stem-all", "POST", "/api/octoway/generator/suno").queryPath("/api/octoway/info/suno?id={id}").task("gen_stem_all");

        SunoGenStemAll(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** ID of the song clip to split Required. */
                public Builder clipId(String value) {
                    if (value != null) {
                        values.put("clipId", value);
                    }
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "suno/gen-stem-all", "clipId");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Suno — Vocal + Instrumental Split.
     *
     * <p><code>POST /api/octoway/generator/suno</code>
     */
    public static final class SunoGenStemTwo extends TaskCapability<SunoGenStemTwo.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("suno/gen-stem-two", "POST", "/api/octoway/generator/suno").queryPath("/api/octoway/info/suno?id={id}").task("gen_stem_two");

        SunoGenStemTwo(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** ID of the song clip to split Required. */
                public Builder clipId(String value) {
                    if (value != null) {
                        values.put("clipId", value);
                    }
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "suno/gen-stem-two", "clipId");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Suno — Cover Image.
     *
     * <p><code>POST /api/octoway/generator/suno</code>
     */
    public static final class SunoImageGenerate extends TaskCapability<SunoImageGenerate.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("suno/image-generate", "POST", "/api/octoway/generator/suno").queryPath("/api/octoway/info/suno?id={id}").task("imageGenerate");

        SunoImageGenerate(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** Cover image description Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** basic (default, 2) / advanced (80) */
                public Builder imageGenCategory(String value) {
                    if (value != null) {
                        values.put("imageGenCategory", value);
                    }
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "suno/image-generate", "prompt");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Suno — Generate from Inspiration.
     *
     * <p><code>POST /api/octoway/generator/suno</code>
     */
    public static final class SunoInspiration extends TaskCapability<SunoInspiration.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("suno/inspiration", "POST", "/api/octoway/generator/suno").queryPath("/api/octoway/info/suno?id={id}").task("inspiration");

        SunoInspiration(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** Model version (v6 recommended) Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Inspiration playlist ID (from playlist_create) Required. */
                public Builder playlistId(String value) {
                    if (value != null) {
                        values.put("playlistId", value);
                    }
                    return this;
                }

                /** Optional extra style description */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Vox Persona mode (optional): with artistClipId + personaStyle="vox" to sing with a voice persona */
                public Builder personaId(String value) {
                    if (value != null) {
                        values.put("personaId", value);
                    }
                    return this;
                }

                /** Style weight; higher sticks closer to tags */
                public Builder styleWeight(double value) {
                    values.put("styleWeight", value);
                    return this;
                }

                /** Original-audio influence weight (for audio-based tasks) */
                public Builder audioWeight(double value) {
                    values.put("audioWeight", value);
                    return this;
                }

                /** Creativity / weirdness; higher is bolder */
                public Builder weirdnessConstraint(double value) {
                    values.put("weirdnessConstraint", value);
                    return this;
                }

                /** Reference clip ID for style */
                public Builder artistClipId(String value) {
                    if (value != null) {
                        values.put("artistClipId", value);
                    }
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "suno/inspiration", "model", "playlistId");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Suno — Generate Lyrics.
     *
     * <p><code>POST /api/octoway/generator/suno</code>
     */
    public static final class SunoLyrics extends TaskCapability<SunoLyrics.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("suno/lyrics", "POST", "/api/octoway/generator/suno").queryPath("/api/octoway/info/suno?id={id}").task("lyrics");

        SunoLyrics(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** Lyric theme description Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "suno/lyrics", "prompt");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Suno — Mashup Two Songs.
     *
     * <p><code>POST /api/octoway/generator/suno</code>
     */
    public static final class SunoMashup extends TaskCapability<SunoMashup.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("suno/mashup", "POST", "/api/octoway/generator/suno").queryPath("/api/octoway/info/suno?id={id}").task("mashup");

        SunoMashup(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** Model version (v6 recommended) Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** The two clip IDs to mash up (exactly 2) Required. */
                public Builder mashupClipIds(List<?> value) {
                    if (value != null) {
                        values.put("mashupClipIds", value);
                    }
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "suno/mashup", "model", "mashupClipIds");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Suno — Merge Two Lyrics.
     *
     * <p><code>POST /api/octoway/generator/suno</code>
     */
    public static final class SunoMashupLyrics extends TaskCapability<SunoMashupLyrics.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("suno/mashup-lyrics", "POST", "/api/octoway/generator/suno").queryPath("/api/octoway/info/suno?id={id}").task("mashupLyrics");

        SunoMashupLyrics(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** First lyrics text Required. */
                public Builder lyricsA(String value) {
                    if (value != null) {
                        values.put("lyricsA", value);
                    }
                    return this;
                }

                /** Second lyrics text Required. */
                public Builder lyricsB(String value) {
                    if (value != null) {
                        values.put("lyricsB", value);
                    }
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "suno/mashup-lyrics", "lyricsA", "lyricsB");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Suno — MIDI Download.
     *
     * <p><code>POST /api/octoway/generator/suno</code>
     */
    public static final class SunoMidi extends TaskCapability<SunoMidi.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("suno/midi", "POST", "/api/octoway/generator/suno").queryPath("/api/octoway/info/suno?id={id}").task("mdi");

        SunoMidi(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** Must be a clipId returned by gen_stem_all on your own account Required. */
                public Builder clipId(String value) {
                    if (value != null) {
                        values.put("clipId", value);
                    }
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "suno/midi", "clipId");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Suno — Voice Persona.
     *
     * <p><code>POST /api/octoway/generator/suno</code>
     */
    public static final class SunoPersona extends TaskCapability<SunoPersona.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("suno/persona", "POST", "/api/octoway/generator/suno").queryPath("/api/octoway/info/suno?id={id}").task("persona");

        SunoPersona(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** Source clip ID providing the voice Required. */
                public Builder clipId(String value) {
                    if (value != null) {
                        values.put("clipId", value);
                    }
                    return this;
                }

                /** Persona name Required. */
                public Builder name(String value) {
                    if (value != null) {
                        values.put("name", value);
                    }
                    return this;
                }

                /** Persona description, e.g. "soulful R&amp;B voice" */
                public Builder description(String value) {
                    if (value != null) {
                        values.put("description", value);
                    }
                    return this;
                }

                /** Whether the persona is public, default false */
                public Builder is_public(boolean value) {
                    values.put("is_public", value);
                    return this;
                }

                /** Persona type, e.g. vox (voice) */
                public Builder persona_type(String value) {
                    if (value != null) {
                        values.put("persona_type", value);
                    }
                    return this;
                }

                /** Vox audio ID (source for extracting the voice) */
                public Builder vox_audio_id(String value) {
                    if (value != null) {
                        values.put("vox_audio_id", value);
                    }
                    return this;
                }

                /** Vocal segment start (seconds) */
                public Builder vocal_start_s(double value) {
                    values.put("vocal_start_s", value);
                    return this;
                }

                /** Vocal segment end (seconds) */
                public Builder vocal_end_s(double value) {
                    values.put("vocal_end_s", value);
                    return this;
                }

                /** Style description, e.g. "soulful vocals, R&amp;B, smooth harmonies" */
                public Builder user_input_styles(String value) {
                    if (value != null) {
                        values.put("user_input_styles", value);
                    }
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "suno/persona", "clipId", "name");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Suno — Create Inspiration Playlist.
     *
     * <p><code>POST /api/octoway/generator/suno</code>
     */
    public static final class SunoPlaylistCreate extends TaskCapability<SunoPlaylistCreate.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("suno/playlist-create", "POST", "/api/octoway/generator/suno").queryPath("/api/octoway/info/suno?id={id}").task("playlist_create");

        SunoPlaylistCreate(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** Inspiration clip IDs (1-4, same account; used as account anchor) Required. */
                public Builder clipIds(List<?> value) {
                    if (value != null) {
                        values.put("clipIds", value);
                    }
                    return this;
                }

                /** Playlist name, default "Untitled" */
                public Builder name(String value) {
                    if (value != null) {
                        values.put("name", value);
                    }
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "suno/playlist-create", "clipIds");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Suno — Remaster.
     *
     * <p><code>POST /api/octoway/generator/suno</code>
     */
    public static final class SunoRemaster extends TaskCapability<SunoRemaster.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("suno/remaster", "POST", "/api/octoway/generator/suno").queryPath("/api/octoway/info/suno?id={id}").task("remaster");

        SunoRemaster(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** ID of the clip to remaster Required. */
                public Builder clipId(String value) {
                    if (value != null) {
                        values.put("clipId", value);
                    }
                    return this;
                }

                /** chirp-carp (V5, recommended) / chirp-bass (V4.5+) Required. */
                public Builder modelName(String value) {
                    if (value != null) {
                        values.put("modelName", value);
                    }
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "suno/remaster", "clipId", "modelName");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Suno — Replace &amp; Auto-merge.
     *
     * <p><code>POST /api/octoway/generator/suno</code>
     */
    public static final class SunoReplaceAuto extends TaskCapability<SunoReplaceAuto.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("suno/replace-auto", "POST", "/api/octoway/generator/suno").queryPath("/api/octoway/info/suno?id={id}").task("replace_auto");

        SunoReplaceAuto(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** Task ID the source song belongs to — source: the taskId returned by the prior generation task (that response’s data.id) Required. */
                public Builder taskId(String value) {
                    if (value != null) {
                        values.put("taskId", value);
                    }
                    return this;
                }

                /** Source song clip ID to edit — source: a song id from that taskId’s result (becomes this edit’s edit_session_id) Required. */
                public Builder clipId(String value) {
                    if (value != null) {
                        values.put("clipId", value);
                    }
                    return this;
                }

                /** Start second of the section to replace — source: chosen by you, must fall within the source track Required. */
                public Builder rangeStartS(double value) {
                    values.put("rangeStartS", value);
                    return this;
                }

                /** End second of the section to replace — source: chosen by you, must be greater than rangeStartS Required. */
                public Builder rangeEndS(double value) {
                    values.put("rangeEndS", value);
                    return this;
                }

                /** New lyrics for the replaced section — source: your input (echoed to result concat_history.infill_lyrics) Required. */
                public Builder infillLyrics(String value) {
                    if (value != null) {
                        values.put("infillLyrics", value);
                    }
                    return this;
                }

                /** Style tags — source: your input, shapes the replaced section’s style (written to result metadata.tags) */
                public Builder tags(String value) {
                    if (value != null) {
                        values.put("tags", value);
                    }
                    return this;
                }

                /** New song title — source: your input (echoed in data.param.title; the finished song.title may keep the original name) */
                public Builder title(String value) {
                    if (value != null) {
                        values.put("title", value);
                    }
                    return this;
                }

                /** smart (default, smart stitching) / classic / fixed — source: your choice */
                public Builder infillType(String value) {
                    if (value != null) {
                        values.put("infillType", value);
                    }
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "suno/replace-auto", "taskId", "clipId", "rangeStartS", "rangeEndS", "infillLyrics");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Suno — Merge Clips.
     *
     * <p><code>POST /api/octoway/generator/suno</code>
     */
    public static final class SunoReplaceMerge extends TaskCapability<SunoReplaceMerge.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("suno/replace-merge", "POST", "/api/octoway/generator/suno").queryPath("/api/octoway/info/suno?id={id}").task("replace_merge");

        SunoReplaceMerge(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** Clip ID to merge Required. */
                public Builder clipId(String value) {
                    if (value != null) {
                        values.put("clipId", value);
                    }
                    return this;
                }

                /** Edit session ID (from a replace_section task) Required. */
                public Builder editSessionId(String value) {
                    if (value != null) {
                        values.put("editSessionId", value);
                    }
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "suno/replace-merge", "clipId", "editSessionId");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Suno — Replace Section.
     *
     * <p><code>POST /api/octoway/generator/suno</code>
     */
    public static final class SunoReplaceSection extends TaskCapability<SunoReplaceSection.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("suno/replace-section", "POST", "/api/octoway/generator/suno").queryPath("/api/octoway/info/suno?id={id}").task("replace_section");

        SunoReplaceSection(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** Task ID the source song belongs to Required. */
                public Builder taskId(String value) {
                    if (value != null) {
                        values.put("taskId", value);
                    }
                    return this;
                }

                /** Source song clip ID Required. */
                public Builder clipId(String value) {
                    if (value != null) {
                        values.put("clipId", value);
                    }
                    return this;
                }

                /** Start second of the section to replace Required. */
                public Builder rangeStartS(double value) {
                    values.put("rangeStartS", value);
                    return this;
                }

                /** End second of the section to replace Required. */
                public Builder rangeEndS(double value) {
                    values.put("rangeEndS", value);
                    return this;
                }

                /** New lyrics for the replaced section Required. */
                public Builder infillLyrics(String value) {
                    if (value != null) {
                        values.put("infillLyrics", value);
                    }
                    return this;
                }

                /** Style tags */
                public Builder tags(String value) {
                    if (value != null) {
                        values.put("tags", value);
                    }
                    return this;
                }

                /** Song title */
                public Builder title(String value) {
                    if (value != null) {
                        values.put("title", value);
                    }
                    return this;
                }

                /** smart (default) / classic / fixed */
                public Builder infillType(String value) {
                    if (value != null) {
                        values.put("infillType", value);
                    }
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "suno/replace-section", "taskId", "clipId", "rangeStartS", "rangeEndS", "infillLyrics");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Suno — Sample.
     *
     * <p><code>POST /api/octoway/generator/suno</code>
     */
    public static final class SunoSample extends TaskCapability<SunoSample.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("suno/sample", "POST", "/api/octoway/generator/suno").queryPath("/api/octoway/info/suno?id={id}").task("sample");

        SunoSample(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** Model version (v6 recommended) Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Source clip ID Required. */
                public Builder clipId(String value) {
                    if (value != null) {
                        values.put("clipId", value);
                    }
                    return this;
                }

                /** Sample start second Required. */
                public Builder rangeStartS(double value) {
                    values.put("rangeStartS", value);
                    return this;
                }

                /** Sample end second Required. */
                public Builder rangeEndS(double value) {
                    values.put("rangeEndS", value);
                    return this;
                }

                /** Style weight; higher sticks closer to tags */
                public Builder styleWeight(double value) {
                    values.put("styleWeight", value);
                    return this;
                }

                /** Original-audio influence weight (for audio-based tasks) */
                public Builder audioWeight(double value) {
                    values.put("audioWeight", value);
                    return this;
                }

                /** Creativity / weirdness; higher is bolder */
                public Builder weirdnessConstraint(double value) {
                    values.put("weirdnessConstraint", value);
                    return this;
                }

                /** Voice persona ID (sing with a persona) */
                public Builder personaId(String value) {
                    if (value != null) {
                        values.put("personaId", value);
                    }
                    return this;
                }

                /** Reference clip ID for style */
                public Builder artistClipId(String value) {
                    if (value != null) {
                        values.put("artistClipId", value);
                    }
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "suno/sample", "model", "clipId", "rangeStartS", "rangeEndS");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Suno — Generate Sound Effect.
     *
     * <p><code>POST /api/octoway/generator/suno</code>
     */
    public static final class SunoSound extends TaskCapability<SunoSound.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("suno/sound", "POST", "/api/octoway/generator/suno").queryPath("/api/octoway/info/suno?id={id}").task("sound");

        SunoSound(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** Model version (v6 recommended) Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Sound object with sub-fields description / type / key / bpm (see below) Required. */
                public Builder sound(Map<String, ?> value) {
                    if (value != null) {
                        values.put("sound", value);
                    }
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "suno/sound", "model", "sound");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Suno — Upload Audio.
     *
     * <p><code>POST /api/octoway/generator/suno</code>
     */
    public static final class SunoUpload extends TaskCapability<SunoUpload.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("suno/upload", "POST", "/api/octoway/generator/suno").queryPath("/api/octoway/info/suno?id={id}").task("upload");

        SunoUpload(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** Downloadable audio URL Required. */
                public Builder audioUrl(String value) {
                    if (value != null) {
                        values.put("audioUrl", value);
                    }
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "suno/upload", "audioUrl");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Suno — Cover Uploaded Audio.
     *
     * <p><code>POST /api/octoway/generator/suno</code>
     */
    public static final class SunoUploadCover extends TaskCapability<SunoUploadCover.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("suno/upload-cover", "POST", "/api/octoway/generator/suno").queryPath("/api/octoway/info/suno?id={id}").task("upload_cover");

        SunoUploadCover(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** Model version (v6 recommended) Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Downloadable URL of your uploaded audio Required. */
                public Builder audioUrl(String value) {
                    if (value != null) {
                        values.put("audioUrl", value);
                    }
                    return this;
                }

                /** Custom mode: when true, prompt is exact lyrics; when false, a style description */
                public Builder customMode(boolean value) {
                    values.put("customMode", value);
                    return this;
                }

                /** Style / rework description, e.g. "make it a female reggae voice" */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Target style tags, e.g. Hip-Hop/Rap, Happy */
                public Builder tags(String value) {
                    if (value != null) {
                        values.put("tags", value);
                    }
                    return this;
                }

                /** Song title */
                public Builder title(String value) {
                    if (value != null) {
                        values.put("title", value);
                    }
                    return this;
                }

                /** Vocal gender: m (male) / f (female) One of: m, f. */
                public Builder vocalGender(String value) {
                    if (value != null) {
                        values.put("vocalGender", value);
                    }
                    return this;
                }

                /** Instrumental only (no vocals), default false */
                public Builder makeInstrumental(boolean value) {
                    values.put("makeInstrumental", value);
                    return this;
                }

                /** Style weight; higher sticks closer to tags */
                public Builder styleWeight(double value) {
                    values.put("styleWeight", value);
                    return this;
                }

                /** Original-audio influence weight (for audio-based tasks) */
                public Builder audioWeight(double value) {
                    values.put("audioWeight", value);
                    return this;
                }

                /** Creativity / weirdness; higher is bolder */
                public Builder weirdnessConstraint(double value) {
                    values.put("weirdnessConstraint", value);
                    return this;
                }

                /** Voice persona ID (sing with a persona) */
                public Builder personaId(String value) {
                    if (value != null) {
                        values.put("personaId", value);
                    }
                    return this;
                }

                /** Reference clip ID for style */
                public Builder artistClipId(String value) {
                    if (value != null) {
                        values.put("artistClipId", value);
                    }
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "suno/upload-cover", "model", "audioUrl");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Suno — Extend Uploaded Audio.
     *
     * <p><code>POST /api/octoway/generator/suno</code>
     */
    public static final class SunoUploadExtend extends TaskCapability<SunoUploadExtend.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("suno/upload-extend", "POST", "/api/octoway/generator/suno").queryPath("/api/octoway/info/suno?id={id}").task("upload_extend");

        SunoUploadExtend(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** Model version (v6 recommended) Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Downloadable URL of your uploaded audio Required. */
                public Builder audioUrl(String value) {
                    if (value != null) {
                        values.put("audioUrl", value);
                    }
                    return this;
                }

                /** Second in the uploaded audio to continue from */
                public Builder continueAt(double value) {
                    values.put("continueAt", value);
                    return this;
                }

                /** Custom mode: when true, prompt is exact lyrics; when false, a style description */
                public Builder customMode(boolean value) {
                    values.put("customMode", value);
                    return this;
                }

                /** Style description or lyrics (depends on customMode) */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Style tags, e.g. Happy, Party */
                public Builder tags(String value) {
                    if (value != null) {
                        values.put("tags", value);
                    }
                    return this;
                }

                /** Style tags to exclude */
                public Builder negativeTags(Object value) {
                    if (value != null) {
                        values.put("negativeTags", value);
                    }
                    return this;
                }

                /** Song title */
                public Builder title(String value) {
                    if (value != null) {
                        values.put("title", value);
                    }
                    return this;
                }

                /** Instrumental only (no vocals), default false */
                public Builder makeInstrumental(boolean value) {
                    values.put("makeInstrumental", value);
                    return this;
                }

                /** Style weight; higher sticks closer to tags */
                public Builder styleWeight(double value) {
                    values.put("styleWeight", value);
                    return this;
                }

                /** Original-audio influence weight (for audio-based tasks) */
                public Builder audioWeight(double value) {
                    values.put("audioWeight", value);
                    return this;
                }

                /** Creativity / weirdness; higher is bolder */
                public Builder weirdnessConstraint(double value) {
                    values.put("weirdnessConstraint", value);
                    return this;
                }

                /** Voice persona ID (sing with a persona) */
                public Builder personaId(String value) {
                    if (value != null) {
                        values.put("personaId", value);
                    }
                    return this;
                }

                /** Reference clip ID for style */
                public Builder artistClipId(String value) {
                    if (value != null) {
                        values.put("artistClipId", value);
                    }
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "suno/upload-extend", "model", "audioUrl");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Suno — Enhance Tags.
     *
     * <p><code>POST /api/octoway/generator/suno</code>
     */
    public static final class SunoUpsampleTags extends TaskCapability<SunoUpsampleTags.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("suno/upsample-tags", "POST", "/api/octoway/generator/suno").queryPath("/api/octoway/info/suno?id={id}").task("upsample_tags");

        SunoUpsampleTags(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** Style tags/description to enhance Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "suno/upsample-tags", "prompt");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Suno — Reuse Style with New Lyrics.
     *
     * <p><code>POST /api/octoway/generator/suno</code>
     */
    public static final class SunoUseStylesLyrics extends TaskCapability<SunoUseStylesLyrics.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("suno/use-styles-lyrics", "POST", "/api/octoway/generator/suno").queryPath("/api/octoway/info/suno?id={id}").task("use_styles_lyrics");

        SunoUseStylesLyrics(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** Model version (v6 recommended) Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Source clip ID providing the style Required. */
                public Builder clipId(String value) {
                    if (value != null) {
                        values.put("clipId", value);
                    }
                    return this;
                }

                /** New lyrics Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Style weight; higher sticks closer to tags */
                public Builder styleWeight(double value) {
                    values.put("styleWeight", value);
                    return this;
                }

                /** Original-audio influence weight (for audio-based tasks) */
                public Builder audioWeight(double value) {
                    values.put("audioWeight", value);
                    return this;
                }

                /** Creativity / weirdness; higher is bolder */
                public Builder weirdnessConstraint(double value) {
                    values.put("weirdnessConstraint", value);
                    return this;
                }

                /** Voice persona ID (sing with a persona) */
                public Builder personaId(String value) {
                    if (value != null) {
                        values.put("personaId", value);
                    }
                    return this;
                }

                /** Reference clip ID for style */
                public Builder artistClipId(String value) {
                    if (value != null) {
                        values.put("artistClipId", value);
                    }
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "suno/use-styles-lyrics", "model", "clipId", "prompt");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Suno — Standalone Video.
     *
     * <p><code>POST /api/octoway/generator/suno</code>
     */
    public static final class SunoVideoStandalone extends TaskCapability<SunoVideoStandalone.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("suno/video-standalone", "POST", "/api/octoway/generator/suno").queryPath("/api/octoway/info/suno?id={id}").task("videoStandaloneGenerate");

        SunoVideoStandalone(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** Video scene description Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Duration (sec), 5-30, default 5 */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "suno/video-standalone", "prompt");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Suno — Voice Persona ②: Complete.
     *
     * <p><code>POST /api/octoway/generator/suno</code>
     */
    public static final class SunoVoicePersonaComplete extends TaskCapability<SunoVoicePersonaComplete.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("suno/voice-persona-complete", "POST", "/api/octoway/generator/suno").queryPath("/api/octoway/info/suno?id={id}").task("voicePersona_complete");

        SunoVoicePersonaComplete(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** Session taskId returned by voicePersona_init Required. */
                public Builder taskId(String value) {
                    if (value != null) {
                        values.put("taskId", value);
                    }
                    return this;
                }

                /** URL of the recording reading the verification phrase Required. */
                public Builder verificationAudioUrl(String value) {
                    if (value != null) {
                        values.put("verificationAudioUrl", value);
                    }
                    return this;
                }

                /** Persona name Required. */
                public Builder name(String value) {
                    if (value != null) {
                        values.put("name", value);
                    }
                    return this;
                }

                /** Persona description (optional) */
                public Builder description(String value) {
                    if (value != null) {
                        values.put("description", value);
                    }
                    return this;
                }

                /** Whether the persona is public, default false */
                public Builder isPublic(boolean value) {
                    values.put("isPublic", value);
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "suno/voice-persona-complete", "taskId", "verificationAudioUrl", "name");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Suno — Voice Persona ①: Init.
     *
     * <p><code>POST /api/octoway/generator/suno</code>
     */
    public static final class SunoVoicePersonaInit extends TaskCapability<SunoVoicePersonaInit.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("suno/voice-persona-init", "POST", "/api/octoway/generator/suno").queryPath("/api/octoway/info/suno?id={id}").task("voicePersona_init");

        SunoVoicePersonaInit(HttpCore http) {
            super(http, DESCRIPTOR);
        }

        /** Parameters of this call. Use {@link #builder()}. */
        public static final class Request extends RequestParams {
            private Request(Map<String, Object> values) {
                super(values);
            }

            public static Builder builder() {
                return new Builder();
            }

            /** Builds a {@link Request}. Unset optional parameters are simply not sent. */
            public static final class Builder {
                private final Map<String, Object> values = new LinkedHashMap<String, Object>();

                /** Downloadable URL of your voice audio (WAV/MP3) Required. */
                public Builder voiceAudioUrl(String value) {
                    if (value != null) {
                        values.put("voiceAudioUrl", value);
                    }
                    return this;
                }

                /** Verification-phrase language: zh/en/ja/ko/es/fr/de/pt/ru/hi Required. */
                public Builder language(String value) {
                    if (value != null) {
                        values.put("language", value);
                    }
                    return this;
                }

                /** Vocal extraction start second, default 0 */
                public Builder vocalStartS(double value) {
                    values.put("vocalStartS", value);
                    return this;
                }

                /** Vocal extraction end second, default auto-detected */
                public Builder vocalEndS(double value) {
                    values.put("vocalEndS", value);
                    return this;
                }

                /** Sets a parameter that has no typed method yet (for example one added after this SDK was released). */
                public Builder put(String name, Object value) {
                    if (value != null) {
                        values.put(name, value);
                    }
                    return this;
                }

                /** Fails right away (before any request) when a required parameter is missing. */
                public Request build() {
                    RequestParams.require(values, "suno/voice-persona-init", "voiceAudioUrl", "language");
                    return new Request(values);
                }
            }
        }
    }

    public static final class SunoNs {
        private final SunoAddInstrumental addInstrumental;
        private final SunoAddVocals addVocals;
        private final SunoAdjustSpeed adjustSpeed;
        private final SunoAudioCrop audioCrop;
        private final SunoAudioFade audioFade;
        private final SunoCover cover;
        private final SunoCreate create;
        private final SunoCustomModel customModel;
        private final SunoDownload download;
        private final SunoExport export;
        private final SunoExtend extend;
        private final SunoGenStemAll genStemAll;
        private final SunoGenStemTwo genStemTwo;
        private final SunoImageGenerate imageGenerate;
        private final SunoInspiration inspiration;
        private final SunoLyrics lyrics;
        private final SunoMashup mashup;
        private final SunoMashupLyrics mashupLyrics;
        private final SunoMidi midi;
        private final SunoPersona persona;
        private final SunoPlaylistCreate playlistCreate;
        private final SunoRemaster remaster;
        private final SunoReplaceAuto replaceAuto;
        private final SunoReplaceMerge replaceMerge;
        private final SunoReplaceSection replaceSection;
        private final SunoSample sample;
        private final SunoSound sound;
        private final SunoUpload upload;
        private final SunoUploadCover uploadCover;
        private final SunoUploadExtend uploadExtend;
        private final SunoUpsampleTags upsampleTags;
        private final SunoUseStylesLyrics useStylesLyrics;
        private final SunoVideoStandalone videoStandalone;
        private final SunoVoicePersonaComplete voicePersonaComplete;
        private final SunoVoicePersonaInit voicePersonaInit;

        SunoNs(HttpCore http) {
            this.addInstrumental = new SunoAddInstrumental(http);
            this.addVocals = new SunoAddVocals(http);
            this.adjustSpeed = new SunoAdjustSpeed(http);
            this.audioCrop = new SunoAudioCrop(http);
            this.audioFade = new SunoAudioFade(http);
            this.cover = new SunoCover(http);
            this.create = new SunoCreate(http);
            this.customModel = new SunoCustomModel(http);
            this.download = new SunoDownload(http);
            this.export = new SunoExport(http);
            this.extend = new SunoExtend(http);
            this.genStemAll = new SunoGenStemAll(http);
            this.genStemTwo = new SunoGenStemTwo(http);
            this.imageGenerate = new SunoImageGenerate(http);
            this.inspiration = new SunoInspiration(http);
            this.lyrics = new SunoLyrics(http);
            this.mashup = new SunoMashup(http);
            this.mashupLyrics = new SunoMashupLyrics(http);
            this.midi = new SunoMidi(http);
            this.persona = new SunoPersona(http);
            this.playlistCreate = new SunoPlaylistCreate(http);
            this.remaster = new SunoRemaster(http);
            this.replaceAuto = new SunoReplaceAuto(http);
            this.replaceMerge = new SunoReplaceMerge(http);
            this.replaceSection = new SunoReplaceSection(http);
            this.sample = new SunoSample(http);
            this.sound = new SunoSound(http);
            this.upload = new SunoUpload(http);
            this.uploadCover = new SunoUploadCover(http);
            this.uploadExtend = new SunoUploadExtend(http);
            this.upsampleTags = new SunoUpsampleTags(http);
            this.useStylesLyrics = new SunoUseStylesLyrics(http);
            this.videoStandalone = new SunoVideoStandalone(http);
            this.voicePersonaComplete = new SunoVoicePersonaComplete(http);
            this.voicePersonaInit = new SunoVoicePersonaInit(http);
        }

        public SunoAddInstrumental addInstrumental() {
            return addInstrumental;
        }

        public SunoAddVocals addVocals() {
            return addVocals;
        }

        public SunoAdjustSpeed adjustSpeed() {
            return adjustSpeed;
        }

        public SunoAudioCrop audioCrop() {
            return audioCrop;
        }

        public SunoAudioFade audioFade() {
            return audioFade;
        }

        public SunoCover cover() {
            return cover;
        }

        public SunoCreate create() {
            return create;
        }

        public SunoCustomModel customModel() {
            return customModel;
        }

        public SunoDownload download() {
            return download;
        }

        public SunoExport export() {
            return export;
        }

        public SunoExtend extend() {
            return extend;
        }

        public SunoGenStemAll genStemAll() {
            return genStemAll;
        }

        public SunoGenStemTwo genStemTwo() {
            return genStemTwo;
        }

        public SunoImageGenerate imageGenerate() {
            return imageGenerate;
        }

        public SunoInspiration inspiration() {
            return inspiration;
        }

        public SunoLyrics lyrics() {
            return lyrics;
        }

        public SunoMashup mashup() {
            return mashup;
        }

        public SunoMashupLyrics mashupLyrics() {
            return mashupLyrics;
        }

        public SunoMidi midi() {
            return midi;
        }

        public SunoPersona persona() {
            return persona;
        }

        public SunoPlaylistCreate playlistCreate() {
            return playlistCreate;
        }

        public SunoRemaster remaster() {
            return remaster;
        }

        public SunoReplaceAuto replaceAuto() {
            return replaceAuto;
        }

        public SunoReplaceMerge replaceMerge() {
            return replaceMerge;
        }

        public SunoReplaceSection replaceSection() {
            return replaceSection;
        }

        public SunoSample sample() {
            return sample;
        }

        public SunoSound sound() {
            return sound;
        }

        public SunoUpload upload() {
            return upload;
        }

        public SunoUploadCover uploadCover() {
            return uploadCover;
        }

        public SunoUploadExtend uploadExtend() {
            return uploadExtend;
        }

        public SunoUpsampleTags upsampleTags() {
            return upsampleTags;
        }

        public SunoUseStylesLyrics useStylesLyrics() {
            return useStylesLyrics;
        }

        public SunoVideoStandalone videoStandalone() {
            return videoStandalone;
        }

        public SunoVoicePersonaComplete voicePersonaComplete() {
            return voicePersonaComplete;
        }

        public SunoVoicePersonaInit voicePersonaInit() {
            return voicePersonaInit;
        }
    }
}
