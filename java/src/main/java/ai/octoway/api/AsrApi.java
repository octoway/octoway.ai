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

/** <code>client.asr()</code>: generated from the spec. */
@SuppressWarnings({"unused", "rawtypes"})
public final class AsrApi {
    private final QwenAsrNs qwenAsr;

    /** Created by the client; not meant to be called directly. */
    public AsrApi(HttpCore http) {
        this.qwenAsr = new QwenAsrNs(http);
    }

    public QwenAsrNs qwenAsr() {
        return qwenAsr;
    }

    /**
     * Qwen ASR — Fast Recognition (Text).
     *
     * <p><code>POST /api/octoway/generator/qwen</code>
     */
    public static final class QwenAsrFastRecognition extends TaskCapability<QwenAsrFastRecognition.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("qwen-asr/fast-recognition", "POST", "/api/octoway/generator/qwen").queryPath("/api/octoway/info/qwen?id={id}");

        QwenAsrFastRecognition(HttpCore http) {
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

                /** qwen3-asr-flash Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Input audio file URL (replaces prompt; ASR has no prompt). Required. */
                public Builder audioUrl(String value) {
                    if (value != null) {
                        values.put("audioUrl", value);
                    }
                    return this;
                }

                /** ⚠️ Input audio duration in seconds — drives billing. Default 5; always pass the real length or billing is badly underestimated. Required. */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** Completion webhook URL (optional). */
                public Builder webhookUrl(String value) {
                    if (value != null) {
                        values.put("webhookUrl", value);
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
                    RequestParams.require(values, "qwen-asr/fast-recognition", "model", "audioUrl", "duration");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Qwen ASR — File Transcription.
     *
     * <p><code>POST /api/octoway/generator/qwen</code>
     */
    public static final class QwenAsrFileTranscription extends TaskCapability<QwenAsrFileTranscription.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("qwen-asr/file-transcription", "POST", "/api/octoway/generator/qwen").queryPath("/api/octoway/info/qwen?id={id}");

        QwenAsrFileTranscription(HttpCore http) {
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

                /** fun-asr / fun-asr-mtl (multilingual) / qwen3-asr-flash-filetrans Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Input audio file URL (replaces prompt; ASR has no prompt). Required. */
                public Builder audioUrl(String value) {
                    if (value != null) {
                        values.put("audioUrl", value);
                    }
                    return this;
                }

                /** ⚠️ Input audio duration in seconds — drives billing. Default 5; always pass the real length or billing is badly underestimated. Required. */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** Completion webhook URL (optional). */
                public Builder webhookUrl(String value) {
                    if (value != null) {
                        values.put("webhookUrl", value);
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
                    RequestParams.require(values, "qwen-asr/file-transcription", "model", "audioUrl", "duration");
                    return new Request(values);
                }
            }
        }
    }

    public static final class QwenAsrNs {
        private final QwenAsrFastRecognition fastRecognition;
        private final QwenAsrFileTranscription fileTranscription;

        QwenAsrNs(HttpCore http) {
            this.fastRecognition = new QwenAsrFastRecognition(http);
            this.fileTranscription = new QwenAsrFileTranscription(http);
        }

        public QwenAsrFastRecognition fastRecognition() {
            return fastRecognition;
        }

        public QwenAsrFileTranscription fileTranscription() {
            return fileTranscription;
        }
    }
}
