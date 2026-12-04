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

/** <code>client.tts()</code>: generated from the spec. */
@SuppressWarnings({"unused", "rawtypes"})
public final class TtsApi {
    private final Synthesize synthesize;

    /** Created by the client; not meant to be called directly. */
    public TtsApi(HttpCore http) {
        this.synthesize = new Synthesize(http);
    }

    public Synthesize synthesize() {
        return synthesize;
    }

    /**
     * Text to speech.
     *
     * <p><code>POST /v1/tts</code>
     */
    public static final class Synthesize extends DirectCapability<Synthesize.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("tts/synthesize", "POST", "/v1/tts");

        Synthesize(HttpCore http) {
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

                /** Text to synthesize (long text is auto-segmented and stitched); up to ~256KB. Mutually exclusive with segments */
                public Builder text(String value) {
                    if (value != null) {
                        values.put("text", value);
                    }
                    return this;
                }

                /** Per-sentence rate / pitch / volume — see “Per-sentence control”. Mutually exclusive with text, max 200 segments */
                public Builder segments(List<?> value) {
                    if (value != null) {
                        values.put("segments", value);
                    }
                    return this;
                }

                /** Voice — use a shortName from GET /v1/tts/voices; if set it must be a supported voice */
                public Builder voice(String value) {
                    if (value != null) {
                        values.put("voice", value);
                    }
                    return this;
                }

                /** Output format: mp3 (default) / mp3-high / webm (web playback, max 2000 chars per request) — see “Output formats” */
                public Builder format(String value) {
                    if (value != null) {
                        values.put("format", value);
                    }
                    return this;
                }

                /** Rate: x-slow / slow / medium / fast / x-fast / default, or percentage +40% / -20%, or a multiplier like 1.0 */
                public Builder rate(String value) {
                    if (value != null) {
                        values.put("rate", value);
                    }
                    return this;
                }

                /** Pitch: x-low ~ x-high / default, or a signed offset +2st / -5Hz / +10%, or an absolute value like 150Hz */
                public Builder pitch(String value) {
                    if (value != null) {
                        values.put("pitch", value);
                    }
                    return this;
                }

                /** Volume: silent / x-soft / soft / medium / loud / x-loud / default, or +20% / +6dB / 0–100 */
                public Builder volume(String value) {
                    if (value != null) {
                        values.put("volume", value);
                    }
                    return this;
                }

                /** Also return an SRT subtitle strictly aligned to the audio — see “Subtitles”. No extra charge */
                public Builder subtitle(boolean value) {
                    values.put("subtitle", value);
                    return this;
                }

                /** Omit (or edge) for the default channel described in this table; set a Qwen model id to switch — its params are in the “Qwen models” tab. Case-sensitive */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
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
                    return new Request(values);
                }
            }
        }
    }
}
