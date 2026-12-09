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

/** <code>client.video()</code>: generated from the spec. */
@SuppressWarnings({"unused", "rawtypes"})
public final class VideoApi {
    private final GrokNs grok;
    private final HappywanNs happywan;
    private final HunyuanNs hunyuan;
    private final KlingNs kling;
    private final MingmouNs mingmou;
    private final MinimaxNs minimax;
    private final PixverseNs pixverse;
    private final QwenVideoNs qwenVideo;
    private final Seedance2Ns seedance2;
    private final Sora2Ns sora2;
    private final VeoNs veo;
    private final ViduNs vidu;
    private final ViralCloneNs viralClone;
    private final VproNs vpro;

    /** Created by the client; not meant to be called directly. */
    public VideoApi(HttpCore http) {
        this.grok = new GrokNs(http);
        this.happywan = new HappywanNs(http);
        this.hunyuan = new HunyuanNs(http);
        this.kling = new KlingNs(http);
        this.mingmou = new MingmouNs(http);
        this.minimax = new MinimaxNs(http);
        this.pixverse = new PixverseNs(http);
        this.qwenVideo = new QwenVideoNs(http);
        this.seedance2 = new Seedance2Ns(http);
        this.sora2 = new Sora2Ns(http);
        this.veo = new VeoNs(http);
        this.vidu = new ViduNs(http);
        this.viralClone = new ViralCloneNs(http);
        this.vpro = new VproNs(http);
    }

    public GrokNs grok() {
        return grok;
    }

    public HappywanNs happywan() {
        return happywan;
    }

    public HunyuanNs hunyuan() {
        return hunyuan;
    }

    public KlingNs kling() {
        return kling;
    }

    public MingmouNs mingmou() {
        return mingmou;
    }

    public MinimaxNs minimax() {
        return minimax;
    }

    public PixverseNs pixverse() {
        return pixverse;
    }

    public QwenVideoNs qwenVideo() {
        return qwenVideo;
    }

    public Seedance2Ns seedance2() {
        return seedance2;
    }

    public Sora2Ns sora2() {
        return sora2;
    }

    public VeoNs veo() {
        return veo;
    }

    public ViduNs vidu() {
        return vidu;
    }

    public ViralCloneNs viralClone() {
        return viralClone;
    }

    public VproNs vpro() {
        return vpro;
    }

    /**
     * Grok Video — grok-imagine-video.
     *
     * <p><code>POST /api/octoway/generator/grok</code>
     */
    public static final class GrokGrokImagineVideo extends TaskCapability<GrokGrokImagineVideo.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("grok/grok-imagine-video", "POST", "/api/octoway/generator/grok").queryPath("/api/octoway/info/grok?id={id}");

        GrokGrokImagineVideo(HttpCore http) {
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

                /** Fixed: grok-imagine-video Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Video description */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Image-to-video reference image(s), multiple supported (optional). */
                public Builder imageUrls(List<?> value) {
                    if (value != null) {
                        values.put("imageUrls", value);
                    }
                    return this;
                }

                /** Duration (sec), custom &gt;=1, default 6; directly affects billing. */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** 480p / 720p only (invalid falls back to 480p), default 480p. */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9 */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** fun / normal / spicy (invalid ignored) */
                public Builder mode(String value) {
                    if (value != null) {
                        values.put("mode", value);
                    }
                    return this;
                }

                /** Enable NSFW check, default false */
                public Builder nsfwChecker(boolean value) {
                    values.put("nsfwChecker", value);
                    return this;
                }

                /** Completion callback URL */
                public Builder callBackUrl(String value) {
                    if (value != null) {
                        values.put("callBackUrl", value);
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
                    RequestParams.require(values, "grok/grok-imagine-video", "model");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Grok Video — grok-imagine-video-1.5-preview.
     *
     * <p><code>POST /api/octoway/generator/grok</code>
     */
    public static final class GrokGrokImagineVideo15Preview extends TaskCapability<GrokGrokImagineVideo15Preview.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("grok/grok-imagine-video-1.5-preview", "POST", "/api/octoway/generator/grok").queryPath("/api/octoway/info/grok?id={id}");

        GrokGrokImagineVideo15Preview(HttpCore http) {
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

                /** Fixed: grok-imagine-video-1.5-preview Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Video description */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Image-to-video reference image, single only (optional). */
                public Builder imageUrls(List<?> value) {
                    if (value != null) {
                        values.put("imageUrls", value);
                    }
                    return this;
                }

                /** Duration (sec), custom &gt;=1, default 6; directly affects billing. */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** 480p / 720p only (invalid falls back to 480p), default 480p. */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9 */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** fun / normal / spicy (invalid ignored) */
                public Builder mode(String value) {
                    if (value != null) {
                        values.put("mode", value);
                    }
                    return this;
                }

                /** Enable NSFW check, default false */
                public Builder nsfwChecker(boolean value) {
                    values.put("nsfwChecker", value);
                    return this;
                }

                /** Completion callback URL */
                public Builder callBackUrl(String value) {
                    if (value != null) {
                        values.put("callBackUrl", value);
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
                    RequestParams.require(values, "grok/grok-imagine-video-1.5-preview", "model");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Grok Video — grok-video-1.5-max.
     *
     * <p><code>POST /api/octoway/generator/grok</code>
     */
    public static final class GrokGrokVideo15Max extends TaskCapability<GrokGrokVideo15Max.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("grok/grok-video-1.5-max", "POST", "/api/octoway/generator/grok").queryPath("/api/octoway/info/grok?id={id}");

        GrokGrokVideo15Max(HttpCore http) {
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

                /** Fixed: grok-video-1.5-max Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Video description */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** First-frame reference image for image-to-video (optional). */
                public Builder imageUrls(List<?> value) {
                    if (value != null) {
                        values.put("imageUrls", value);
                    }
                    return this;
                }

                /** Duration (sec), custom &gt;=1, default 6; directly affects billing. */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** 480p / 540p / 720p / 1080p, default 480p. */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9 */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** fun / normal / spicy (invalid ignored) */
                public Builder mode(String value) {
                    if (value != null) {
                        values.put("mode", value);
                    }
                    return this;
                }

                /** Enable NSFW check, default false */
                public Builder nsfwChecker(boolean value) {
                    values.put("nsfwChecker", value);
                    return this;
                }

                /** Completion callback URL */
                public Builder callBackUrl(String value) {
                    if (value != null) {
                        values.put("callBackUrl", value);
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
                    RequestParams.require(values, "grok/grok-video-1.5-max", "model");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Grok Video — grok-video-1.5-pro.
     *
     * <p><code>POST /api/octoway/generator/grok</code>
     */
    public static final class GrokGrokVideo15Pro extends TaskCapability<GrokGrokVideo15Pro.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("grok/grok-video-1.5-pro", "POST", "/api/octoway/generator/grok").queryPath("/api/octoway/info/grok?id={id}");

        GrokGrokVideo15Pro(HttpCore http) {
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

                /** Fixed: grok-video-1.5-pro Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Video description */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** First-frame reference image for image-to-video (optional). */
                public Builder imageUrls(List<?> value) {
                    if (value != null) {
                        values.put("imageUrls", value);
                    }
                    return this;
                }

                /** Duration (sec), custom &gt;=1, default 6; directly affects billing. */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** 480p / 540p / 720p / 1080p, default 480p. */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9 */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** fun / normal / spicy (invalid ignored) */
                public Builder mode(String value) {
                    if (value != null) {
                        values.put("mode", value);
                    }
                    return this;
                }

                /** Enable NSFW check, default false */
                public Builder nsfwChecker(boolean value) {
                    values.put("nsfwChecker", value);
                    return this;
                }

                /** Completion callback URL */
                public Builder callBackUrl(String value) {
                    if (value != null) {
                        values.put("callBackUrl", value);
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
                    RequestParams.require(values, "grok/grok-video-1.5-pro", "model");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Grok Video — grok-video-3-max.
     *
     * <p><code>POST /api/octoway/generator/grok</code>
     */
    public static final class GrokGrokVideo3Max extends TaskCapability<GrokGrokVideo3Max.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("grok/grok-video-3-max", "POST", "/api/octoway/generator/grok").queryPath("/api/octoway/info/grok?id={id}");

        GrokGrokVideo3Max(HttpCore http) {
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

                /** Fixed: grok-video-3-max Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Video description */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Optional first-frame reference image. */
                public Builder imageUrls(List<?> value) {
                    if (value != null) {
                        values.put("imageUrls", value);
                    }
                    return this;
                }

                /** Fixed 15s (input ignored). */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** 480p / 540p / 720p / 1080p, default 480p. */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9 */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** fun / normal / spicy (invalid ignored) */
                public Builder mode(String value) {
                    if (value != null) {
                        values.put("mode", value);
                    }
                    return this;
                }

                /** Enable NSFW check, default false */
                public Builder nsfwChecker(boolean value) {
                    values.put("nsfwChecker", value);
                    return this;
                }

                /** Completion callback URL */
                public Builder callBackUrl(String value) {
                    if (value != null) {
                        values.put("callBackUrl", value);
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
                    RequestParams.require(values, "grok/grok-video-3-max", "model");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Grok Video — grok-video-3-pro.
     *
     * <p><code>POST /api/octoway/generator/grok</code>
     */
    public static final class GrokGrokVideo3Pro extends TaskCapability<GrokGrokVideo3Pro.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("grok/grok-video-3-pro", "POST", "/api/octoway/generator/grok").queryPath("/api/octoway/info/grok?id={id}");

        GrokGrokVideo3Pro(HttpCore http) {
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

                /** Fixed: grok-video-3-pro Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Video description */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Optional first-frame reference image. */
                public Builder imageUrls(List<?> value) {
                    if (value != null) {
                        values.put("imageUrls", value);
                    }
                    return this;
                }

                /** Fixed 10s (input ignored). */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** 480p / 540p / 720p / 1080p, default 480p. */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9 */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** fun / normal / spicy (invalid ignored) */
                public Builder mode(String value) {
                    if (value != null) {
                        values.put("mode", value);
                    }
                    return this;
                }

                /** Enable NSFW check, default false */
                public Builder nsfwChecker(boolean value) {
                    values.put("nsfwChecker", value);
                    return this;
                }

                /** Completion callback URL */
                public Builder callBackUrl(String value) {
                    if (value != null) {
                        values.put("callBackUrl", value);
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
                    RequestParams.require(values, "grok/grok-video-3-pro", "model");
                    return new Request(values);
                }
            }
        }
    }

    public static final class GrokNs {
        private final GrokGrokImagineVideo grokImagineVideo;
        private final GrokGrokImagineVideo15Preview grokImagineVideo15Preview;
        private final GrokGrokVideo15Max grokVideo15Max;
        private final GrokGrokVideo15Pro grokVideo15Pro;
        private final GrokGrokVideo3Max grokVideo3Max;
        private final GrokGrokVideo3Pro grokVideo3Pro;

        GrokNs(HttpCore http) {
            this.grokImagineVideo = new GrokGrokImagineVideo(http);
            this.grokImagineVideo15Preview = new GrokGrokImagineVideo15Preview(http);
            this.grokVideo15Max = new GrokGrokVideo15Max(http);
            this.grokVideo15Pro = new GrokGrokVideo15Pro(http);
            this.grokVideo3Max = new GrokGrokVideo3Max(http);
            this.grokVideo3Pro = new GrokGrokVideo3Pro(http);
        }

        public GrokGrokImagineVideo grokImagineVideo() {
            return grokImagineVideo;
        }

        public GrokGrokImagineVideo15Preview grokImagineVideo15Preview() {
            return grokImagineVideo15Preview;
        }

        public GrokGrokVideo15Max grokVideo15Max() {
            return grokVideo15Max;
        }

        public GrokGrokVideo15Pro grokVideo15Pro() {
            return grokVideo15Pro;
        }

        public GrokGrokVideo3Max grokVideo3Max() {
            return grokVideo3Max;
        }

        public GrokGrokVideo3Pro grokVideo3Pro() {
            return grokVideo3Pro;
        }
    }

    /**
     * HappyWan Video — Image / First-Last Frame Video.
     *
     * <p><code>POST /api/octoway/generator/happywan</code>
     */
    public static final class HappywanImageToVideo extends TaskCapability<HappywanImageToVideo.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("happywan/image-to-video", "POST", "/api/octoway/generator/happywan").queryPath("/api/octoway/info/happywan?id={id}");

        HappywanImageToVideo(HttpCore http) {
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

                /** Sub-model: happywan-1.0 / happywan-1.0-prime (see the sub-model table below) Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Video description (optional; materials can drive generation) */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls Required. */
                public Builder firstFrameUrl(String value) {
                    if (value != null) {
                        values.put("firstFrameUrl", value);
                    }
                    return this;
                }

                /** Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition) */
                public Builder lastFrameUrl(String value) {
                    if (value != null) {
                        values.put("lastFrameUrl", value);
                    }
                    return this;
                }

                /** Negative prompt (optional) */
                public Builder negativePrompt(String value) {
                    if (value != null) {
                        values.put("negativePrompt", value);
                    }
                    return this;
                }

                /** Duration (sec), range depends on the sub-model (see table), default 5 */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** 480P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Whether to generate audio (optional; only happywan-1.0 / happywan-1.0-prime; omitted = the model's default behaviour; same price with or without audio) */
                public Builder generateAudio(boolean value) {
                    values.put("generateAudio", value);
                    return this;
                }

                /** Whether to auto-enhance the prompt (optional) */
                public Builder enhancePrompt(boolean value) {
                    values.put("enhancePrompt", value);
                    return this;
                }

                /** Random seed (optional) */
                public Builder seed(long value) {
                    values.put("seed", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnFirstFrame(boolean value) {
                    values.put("returnFirstFrame", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnLastFrame(boolean value) {
                    values.put("returnLastFrame", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnFrameAtSecond(double value) {
                    values.put("returnFrameAtSecond", value);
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
                    RequestParams.require(values, "happywan/image-to-video", "model", "firstFrameUrl");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * HappyWan Video — Reference to Video.
     *
     * <p><code>POST /api/octoway/generator/happywan</code>
     */
    public static final class HappywanReferenceToVideo extends TaskCapability<HappywanReferenceToVideo.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("happywan/reference-to-video", "POST", "/api/octoway/generator/happywan").queryPath("/api/octoway/info/happywan?id={id}");

        HappywanReferenceToVideo(HttpCore http) {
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

                /** Sub-model: happywan-1.0 / happywan-1.0-prime (see the sub-model table below) Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Video description (optional; materials can drive generation) */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Reference image URL array (≤50, publicly reachable); send at least one of imageUrls / videoUrls */
                public Builder imageUrls(List<?> value) {
                    if (value != null) {
                        values.put("imageUrls", value);
                    }
                    return this;
                }

                /** Reference video URL (≤10; only happywan-1.0 / happywan-1.0-prime; billed at the "with reference video" tier) */
                public Builder videoUrls(List<?> value) {
                    if (value != null) {
                        values.put("videoUrls", value);
                    }
                    return this;
                }

                /** Reference audio URL array (≤10, publicly reachable); must be sent together with imageUrls / videoUrls, audio alone cannot drive a video */
                public Builder audioUrls(List<?> value) {
                    if (value != null) {
                        values.put("audioUrls", value);
                    }
                    return this;
                }

                /** Negative prompt (optional) */
                public Builder negativePrompt(String value) {
                    if (value != null) {
                        values.put("negativePrompt", value);
                    }
                    return this;
                }

                /** Duration (sec), range depends on the sub-model (see table), default 5 */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** 480P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Aspect ratio: 21:9 / 16:9 / 9:16 / 3:2 / 2:3 / 3:4 / 4:3 / 1:1 / adaptive (adaptive = the model picks the frame) */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** Whether to generate audio (optional; only happywan-1.0 / happywan-1.0-prime; omitted = the model's default behaviour; same price with or without audio) */
                public Builder generateAudio(boolean value) {
                    values.put("generateAudio", value);
                    return this;
                }

                /** Whether to auto-enhance the prompt (optional) */
                public Builder enhancePrompt(boolean value) {
                    values.put("enhancePrompt", value);
                    return this;
                }

                /** Random seed (optional) */
                public Builder seed(long value) {
                    values.put("seed", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnFirstFrame(boolean value) {
                    values.put("returnFirstFrame", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnLastFrame(boolean value) {
                    values.put("returnLastFrame", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnFrameAtSecond(double value) {
                    values.put("returnFrameAtSecond", value);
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
                    RequestParams.require(values, "happywan/reference-to-video", "model");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * HappyWan Video — Text to Video.
     *
     * <p><code>POST /api/octoway/generator/happywan</code>
     */
    public static final class HappywanTextToVideo extends TaskCapability<HappywanTextToVideo.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("happywan/text-to-video", "POST", "/api/octoway/generator/happywan").queryPath("/api/octoway/info/happywan?id={id}");

        HappywanTextToVideo(HttpCore http) {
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

                /** Sub-model: happywan-1.0 / happywan-1.0-prime (see the sub-model table below) Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Video description (required for text-to-video) Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Negative prompt (optional) */
                public Builder negativePrompt(String value) {
                    if (value != null) {
                        values.put("negativePrompt", value);
                    }
                    return this;
                }

                /** Duration (sec), range depends on the sub-model (see table), default 5 */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** 480P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Aspect ratio: 21:9 / 16:9 / 9:16 / 3:2 / 2:3 / 3:4 / 4:3 / 1:1 / adaptive (adaptive = the model picks the frame) */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** Whether to generate audio (optional; only happywan-1.0 / happywan-1.0-prime; omitted = the model's default behaviour; same price with or without audio) */
                public Builder generateAudio(boolean value) {
                    values.put("generateAudio", value);
                    return this;
                }

                /** Whether to auto-enhance the prompt (optional) */
                public Builder enhancePrompt(boolean value) {
                    values.put("enhancePrompt", value);
                    return this;
                }

                /** Random seed (optional) */
                public Builder seed(long value) {
                    values.put("seed", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnFirstFrame(boolean value) {
                    values.put("returnFirstFrame", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnLastFrame(boolean value) {
                    values.put("returnLastFrame", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnFrameAtSecond(double value) {
                    values.put("returnFrameAtSecond", value);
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
                    RequestParams.require(values, "happywan/text-to-video", "model", "prompt");
                    return new Request(values);
                }
            }
        }
    }

    public static final class HappywanNs {
        private final HappywanImageToVideo imageToVideo;
        private final HappywanReferenceToVideo referenceToVideo;
        private final HappywanTextToVideo textToVideo;

        HappywanNs(HttpCore http) {
            this.imageToVideo = new HappywanImageToVideo(http);
            this.referenceToVideo = new HappywanReferenceToVideo(http);
            this.textToVideo = new HappywanTextToVideo(http);
        }

        public HappywanImageToVideo imageToVideo() {
            return imageToVideo;
        }

        public HappywanReferenceToVideo referenceToVideo() {
            return referenceToVideo;
        }

        public HappywanTextToVideo textToVideo() {
            return textToVideo;
        }
    }

    /**
     * Tencent HunyuanVideo — Image / First-Last Frame Video.
     *
     * <p><code>POST /api/octoway/generator/hunyuan</code>
     */
    public static final class HunyuanImageToVideo extends TaskCapability<HunyuanImageToVideo.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("hunyuan/image-to-video", "POST", "/api/octoway/generator/hunyuan").queryPath("/api/octoway/info/hunyuan?id={id}");

        HunyuanImageToVideo(HttpCore http) {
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

                /** Sub-model: hunyuan-video-1.5 (see the sub-model table below) Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Video description (optional; materials can drive generation) */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls Required. */
                public Builder firstFrameUrl(String value) {
                    if (value != null) {
                        values.put("firstFrameUrl", value);
                    }
                    return this;
                }

                /** Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition) */
                public Builder lastFrameUrl(String value) {
                    if (value != null) {
                        values.put("lastFrameUrl", value);
                    }
                    return this;
                }

                /** Negative prompt (optional) */
                public Builder negativePrompt(String value) {
                    if (value != null) {
                        values.put("negativePrompt", value);
                    }
                    return this;
                }

                /** Duration (sec), range depends on the sub-model (see table), default 5 */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Whether to auto-enhance the prompt (optional) */
                public Builder enhancePrompt(boolean value) {
                    values.put("enhancePrompt", value);
                    return this;
                }

                /** Random seed (optional) */
                public Builder seed(long value) {
                    values.put("seed", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnFirstFrame(boolean value) {
                    values.put("returnFirstFrame", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnLastFrame(boolean value) {
                    values.put("returnLastFrame", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnFrameAtSecond(double value) {
                    values.put("returnFrameAtSecond", value);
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
                    RequestParams.require(values, "hunyuan/image-to-video", "model", "firstFrameUrl");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Tencent HunyuanVideo — Text to Video.
     *
     * <p><code>POST /api/octoway/generator/hunyuan</code>
     */
    public static final class HunyuanTextToVideo extends TaskCapability<HunyuanTextToVideo.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("hunyuan/text-to-video", "POST", "/api/octoway/generator/hunyuan").queryPath("/api/octoway/info/hunyuan?id={id}");

        HunyuanTextToVideo(HttpCore http) {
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

                /** Sub-model: hunyuan-video-1.5 (see the sub-model table below) Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Video description (required for text-to-video) Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Negative prompt (optional) */
                public Builder negativePrompt(String value) {
                    if (value != null) {
                        values.put("negativePrompt", value);
                    }
                    return this;
                }

                /** Duration (sec), range depends on the sub-model (see table), default 5 */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Aspect ratio, e.g. 16:9 / 9:16 / 1:1 */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** Whether to auto-enhance the prompt (optional) */
                public Builder enhancePrompt(boolean value) {
                    values.put("enhancePrompt", value);
                    return this;
                }

                /** Random seed (optional) */
                public Builder seed(long value) {
                    values.put("seed", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnFirstFrame(boolean value) {
                    values.put("returnFirstFrame", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnLastFrame(boolean value) {
                    values.put("returnLastFrame", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnFrameAtSecond(double value) {
                    values.put("returnFrameAtSecond", value);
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
                    RequestParams.require(values, "hunyuan/text-to-video", "model", "prompt");
                    return new Request(values);
                }
            }
        }
    }

    public static final class HunyuanNs {
        private final HunyuanImageToVideo imageToVideo;
        private final HunyuanTextToVideo textToVideo;

        HunyuanNs(HttpCore http) {
            this.imageToVideo = new HunyuanImageToVideo(http);
            this.textToVideo = new HunyuanTextToVideo(http);
        }

        public HunyuanImageToVideo imageToVideo() {
            return imageToVideo;
        }

        public HunyuanTextToVideo textToVideo() {
            return textToVideo;
        }
    }

    /**
     * Kling — Image / First-Last Frame Video.
     *
     * <p><code>POST /api/octoway/generator/kling</code>
     */
    public static final class KlingImageToVideo extends TaskCapability<KlingImageToVideo.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("kling/image-to-video", "POST", "/api/octoway/generator/kling").queryPath("/api/octoway/info/kling?id={id}");

        KlingImageToVideo(HttpCore http) {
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

                /** Sub-model: kling-3.0-turbo / kling-3.0-omni / kling-3.0 / kling-o1 / kling-2.6 / kling-2.5-turbo / kling-2.1 / kling-2.0 / kling-1.6 (see the sub-model table below) Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Video description (optional; materials can drive generation) */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls Required. */
                public Builder firstFrameUrl(String value) {
                    if (value != null) {
                        values.put("firstFrameUrl", value);
                    }
                    return this;
                }

                /** Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition) */
                public Builder lastFrameUrl(String value) {
                    if (value != null) {
                        values.put("lastFrameUrl", value);
                    }
                    return this;
                }

                /** Negative prompt (optional) */
                public Builder negativePrompt(String value) {
                    if (value != null) {
                        values.put("negativePrompt", value);
                    }
                    return this;
                }

                /** Duration (sec), range depends on the sub-model (see table), default 5 */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Whether to generate audio, default false (only kling-3.0-omni / kling-3.0 / kling-2.6; billed at the audio tier) */
                public Builder generateAudio(boolean value) {
                    values.put("generateAudio", value);
                    return this;
                }

                /** Whether to auto-enhance the prompt (optional) */
                public Builder enhancePrompt(boolean value) {
                    values.put("enhancePrompt", value);
                    return this;
                }

                /** Random seed (optional) */
                public Builder seed(long value) {
                    values.put("seed", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnFirstFrame(boolean value) {
                    values.put("returnFirstFrame", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnLastFrame(boolean value) {
                    values.put("returnLastFrame", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnFrameAtSecond(double value) {
                    values.put("returnFrameAtSecond", value);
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
                    RequestParams.require(values, "kling/image-to-video", "model", "firstFrameUrl");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Kling — Reference to Video.
     *
     * <p><code>POST /api/octoway/generator/kling</code>
     */
    public static final class KlingReferenceToVideo extends TaskCapability<KlingReferenceToVideo.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("kling/reference-to-video", "POST", "/api/octoway/generator/kling").queryPath("/api/octoway/info/kling?id={id}");

        KlingReferenceToVideo(HttpCore http) {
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

                /** Sub-model: kling-3.0-turbo / kling-3.0-omni / kling-3.0 / kling-o1 / kling-2.6 / kling-2.5-turbo / kling-2.1 / kling-2.0 / kling-1.6 (see the sub-model table below) Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Video description (optional; materials can drive generation) */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Reference image URL array (≤7, publicly reachable); send at least one of imageUrls / videoUrls */
                public Builder imageUrls(List<?> value) {
                    if (value != null) {
                        values.put("imageUrls", value);
                    }
                    return this;
                }

                /** Reference video URL (≤1; only kling-3.0-omni / kling-o1; billed at the "with reference video" tier and cannot be combined with audio) */
                public Builder videoUrls(List<?> value) {
                    if (value != null) {
                        values.put("videoUrls", value);
                    }
                    return this;
                }

                /** Negative prompt (optional) */
                public Builder negativePrompt(String value) {
                    if (value != null) {
                        values.put("negativePrompt", value);
                    }
                    return this;
                }

                /** Duration (sec), range depends on the sub-model (see table), default 5 */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Aspect ratio, e.g. 16:9 / 9:16 / 1:1 */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** Whether to generate audio, default false (only kling-3.0-omni / kling-3.0 / kling-2.6; billed at the audio tier) */
                public Builder generateAudio(boolean value) {
                    values.put("generateAudio", value);
                    return this;
                }

                /** Whether to auto-enhance the prompt (optional) */
                public Builder enhancePrompt(boolean value) {
                    values.put("enhancePrompt", value);
                    return this;
                }

                /** Random seed (optional) */
                public Builder seed(long value) {
                    values.put("seed", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnFirstFrame(boolean value) {
                    values.put("returnFirstFrame", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnLastFrame(boolean value) {
                    values.put("returnLastFrame", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnFrameAtSecond(double value) {
                    values.put("returnFrameAtSecond", value);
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
                    RequestParams.require(values, "kling/reference-to-video", "model");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Kling — Text to Video.
     *
     * <p><code>POST /api/octoway/generator/kling</code>
     */
    public static final class KlingTextToVideo extends TaskCapability<KlingTextToVideo.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("kling/text-to-video", "POST", "/api/octoway/generator/kling").queryPath("/api/octoway/info/kling?id={id}");

        KlingTextToVideo(HttpCore http) {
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

                /** Sub-model: kling-3.0-turbo / kling-3.0-omni / kling-3.0 / kling-o1 / kling-2.6 / kling-2.5-turbo / kling-2.1 / kling-2.0 / kling-1.6 (see the sub-model table below) Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Video description (required for text-to-video) Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Negative prompt (optional) */
                public Builder negativePrompt(String value) {
                    if (value != null) {
                        values.put("negativePrompt", value);
                    }
                    return this;
                }

                /** Duration (sec), range depends on the sub-model (see table), default 5 */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Aspect ratio, e.g. 16:9 / 9:16 / 1:1 */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** Whether to generate audio, default false (only kling-3.0-omni / kling-3.0 / kling-2.6; billed at the audio tier) */
                public Builder generateAudio(boolean value) {
                    values.put("generateAudio", value);
                    return this;
                }

                /** Whether to auto-enhance the prompt (optional) */
                public Builder enhancePrompt(boolean value) {
                    values.put("enhancePrompt", value);
                    return this;
                }

                /** Random seed (optional) */
                public Builder seed(long value) {
                    values.put("seed", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnFirstFrame(boolean value) {
                    values.put("returnFirstFrame", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnLastFrame(boolean value) {
                    values.put("returnLastFrame", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnFrameAtSecond(double value) {
                    values.put("returnFrameAtSecond", value);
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
                    RequestParams.require(values, "kling/text-to-video", "model", "prompt");
                    return new Request(values);
                }
            }
        }
    }

    public static final class KlingNs {
        private final KlingImageToVideo imageToVideo;
        private final KlingReferenceToVideo referenceToVideo;
        private final KlingTextToVideo textToVideo;

        KlingNs(HttpCore http) {
            this.imageToVideo = new KlingImageToVideo(http);
            this.referenceToVideo = new KlingReferenceToVideo(http);
            this.textToVideo = new KlingTextToVideo(http);
        }

        public KlingImageToVideo imageToVideo() {
            return imageToVideo;
        }

        public KlingReferenceToVideo referenceToVideo() {
            return referenceToVideo;
        }

        public KlingTextToVideo textToVideo() {
            return textToVideo;
        }
    }

    /**
     * Tencent Mingmou — Image / First-Last Frame Video.
     *
     * <p><code>POST /api/octoway/generator/mingmou</code>
     */
    public static final class MingmouImageToVideo extends TaskCapability<MingmouImageToVideo.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("mingmou/image-to-video", "POST", "/api/octoway/generator/mingmou").queryPath("/api/octoway/info/mingmou?id={id}");

        MingmouImageToVideo(HttpCore http) {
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

                /** Sub-model: mingmou-1.0 (see the sub-model table below) Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Video description (optional; materials can drive generation) */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls Required. */
                public Builder firstFrameUrl(String value) {
                    if (value != null) {
                        values.put("firstFrameUrl", value);
                    }
                    return this;
                }

                /** Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition) */
                public Builder lastFrameUrl(String value) {
                    if (value != null) {
                        values.put("lastFrameUrl", value);
                    }
                    return this;
                }

                /** Negative prompt (optional) */
                public Builder negativePrompt(String value) {
                    if (value != null) {
                        values.put("negativePrompt", value);
                    }
                    return this;
                }

                /** Duration (sec), range depends on the sub-model (see table), default 5 */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Whether to auto-enhance the prompt (optional) */
                public Builder enhancePrompt(boolean value) {
                    values.put("enhancePrompt", value);
                    return this;
                }

                /** Random seed (optional) */
                public Builder seed(long value) {
                    values.put("seed", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnFirstFrame(boolean value) {
                    values.put("returnFirstFrame", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnLastFrame(boolean value) {
                    values.put("returnLastFrame", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnFrameAtSecond(double value) {
                    values.put("returnFrameAtSecond", value);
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
                    RequestParams.require(values, "mingmou/image-to-video", "model", "firstFrameUrl");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Tencent Mingmou — Text to Video.
     *
     * <p><code>POST /api/octoway/generator/mingmou</code>
     */
    public static final class MingmouTextToVideo extends TaskCapability<MingmouTextToVideo.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("mingmou/text-to-video", "POST", "/api/octoway/generator/mingmou").queryPath("/api/octoway/info/mingmou?id={id}");

        MingmouTextToVideo(HttpCore http) {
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

                /** Sub-model: mingmou-1.0 (see the sub-model table below) Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Video description (required for text-to-video) Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Negative prompt (optional) */
                public Builder negativePrompt(String value) {
                    if (value != null) {
                        values.put("negativePrompt", value);
                    }
                    return this;
                }

                /** Duration (sec), range depends on the sub-model (see table), default 5 */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Aspect ratio, e.g. 16:9 / 9:16 / 1:1 */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** Whether to auto-enhance the prompt (optional) */
                public Builder enhancePrompt(boolean value) {
                    values.put("enhancePrompt", value);
                    return this;
                }

                /** Random seed (optional) */
                public Builder seed(long value) {
                    values.put("seed", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnFirstFrame(boolean value) {
                    values.put("returnFirstFrame", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnLastFrame(boolean value) {
                    values.put("returnLastFrame", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnFrameAtSecond(double value) {
                    values.put("returnFrameAtSecond", value);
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
                    RequestParams.require(values, "mingmou/text-to-video", "model", "prompt");
                    return new Request(values);
                }
            }
        }
    }

    public static final class MingmouNs {
        private final MingmouImageToVideo imageToVideo;
        private final MingmouTextToVideo textToVideo;

        MingmouNs(HttpCore http) {
            this.imageToVideo = new MingmouImageToVideo(http);
            this.textToVideo = new MingmouTextToVideo(http);
        }

        public MingmouImageToVideo imageToVideo() {
            return imageToVideo;
        }

        public MingmouTextToVideo textToVideo() {
            return textToVideo;
        }
    }

    /**
     * MiniMax — CF Super-res.
     *
     * <p><code>POST /v1/videos</code>
     */
    public static final class MinimaxCf extends TaskCapability<MinimaxCf.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("minimax/cf", "POST", "/v1/videos").queryPath("/v1/videos/{id}");

        MinimaxCf(HttpCore http) {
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

                /** Fixed minimax-h3 */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Workflow; 1 of 3 on this page: cf-multi-reference / cf-mj / cf-fl2v. See the table below for what each does; none of these can be inferred from inputs — you must set it explicitly Required. */
                public Builder workflow_id(String value) {
                    if (value != null) {
                        values.put("workflow_id", value);
                    }
                    return this;
                }

                /** Required. Text description (the new engine always requires prompt — including image-to-video and first/last-frame, e.g. "gentle camera push-in, soft light") Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Reference image URLs, up to 9 (alias: images). Only for cf-multi-reference / cf-mj, where it is required; not accepted by cf-fl2v */
                public Builder image_urls(List<?> value) {
                    if (value != null) {
                        values.put("image_urls", value);
                    }
                    return this;
                }

                /** First-frame keyframe image URL (alias: first_frame_image). Only for cf-fl2v, where it is required */
                public Builder first_image(String value) {
                    if (value != null) {
                        values.put("first_image", value);
                    }
                    return this;
                }

                /** Last-frame keyframe image URL (optional, alias: last_frame_image). Only for cf-fl2v; must accompany first_image — passing last only returns invalid_request */
                public Builder last_image(String value) {
                    if (value != null) {
                        values.put("last_image", value);
                    }
                    return this;
                }

                /** Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (ratio x resolution tier determine the output size; see the size table) */
                public Builder ratio(String value) {
                    if (value != null) {
                        values.put("ratio", value);
                    }
                    return this;
                }

                /** Resolution tier (CF super-res workflow): 2K / 4K, default 2K (480P/768P/1080P not accepted); priced above the standard tiers — see the pricing page */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Duration (sec) integer 4-15, default 4 (alias: seconds); cf-fl2v caps at 10 seconds */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** Reference video URLs, up to 3, as motion/style reference (alias: reference_video). Only for cf-multi-reference / cf-mj */
                public Builder reference_videos(List<?> value) {
                    if (value != null) {
                        values.put("reference_videos", value);
                    }
                    return this;
                }

                /** Audio URLs, up to 3, for audio-guided generation (alias: reference_audios). Only for cf-multi-reference / cf-mj */
                public Builder audio_urls(List<?> value) {
                    if (value != null) {
                        values.put("audio_urls", value);
                    }
                    return this;
                }

                /** Prompt enhancement (optional, boolean); defaults to on if omitted */
                public Builder prompt_enhance(boolean value) {
                    values.put("prompt_enhance", value);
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
                    RequestParams.require(values, "minimax/cf", "workflow_id", "prompt");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * MiniMax — First/Last Frame Video.
     *
     * <p><code>POST /v1/videos</code>
     */
    public static final class MinimaxFl2v extends TaskCapability<MinimaxFl2v.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("minimax/fl2v", "POST", "/v1/videos").queryPath("/v1/videos/{id}");

        MinimaxFl2v(HttpCore http) {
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

                /** Fixed minimax-h3 */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Workflow; this page uses fl2v (omit to infer from inputs: first_image-&gt;fl2v, image_urls-&gt;multi-reference, none-&gt;text-to-video; CF super-res / 4-image / flexible-multi-ref / MJ cannot be inferred and must be set explicitly) */
                public Builder workflow_id(String value) {
                    if (value != null) {
                        values.put("workflow_id", value);
                    }
                    return this;
                }

                /** Required. Text description (the new engine always requires prompt — including image-to-video and first/last-frame, e.g. "gentle camera push-in, soft light") Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** First-frame keyframe image URL (required, alias: first_frame_image); first-only pins the opening frame, the model free-runs the ending Required. */
                public Builder first_image(String value) {
                    if (value != null) {
                        values.put("first_image", value);
                    }
                    return this;
                }

                /** Last-frame keyframe image URL (optional, alias: last_frame_image); must accompany first_image — passing last only returns invalid_request */
                public Builder last_image(String value) {
                    if (value != null) {
                        values.put("last_image", value);
                    }
                    return this;
                }

                /** Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (ratio x resolution tier determine the output size; see the size table) */
                public Builder ratio(String value) {
                    if (value != null) {
                        values.put("ratio", value);
                    }
                    return this;
                }

                /** Resolution tier (case-insensitive): 480P / 768P / 1080P, default 1080P; the unit price varies by tier — see the pricing page */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Duration (sec) integer 4~10, default 4 (alias: seconds) */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** Prompt enhancement (optional, boolean); defaults to on if omitted */
                public Builder prompt_enhance(boolean value) {
                    values.put("prompt_enhance", value);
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
                    RequestParams.require(values, "minimax/fl2v", "prompt", "first_image");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * MiniMax — Flexible Multi-reference.
     *
     * <p><code>POST /v1/videos</code>
     */
    public static final class MinimaxLhMultiReference extends TaskCapability<MinimaxLhMultiReference.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("minimax/lh-multi-reference", "POST", "/v1/videos").queryPath("/v1/videos/{id}");

        MinimaxLhMultiReference(HttpCore http) {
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

                /** Fixed minimax-h3 */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Workflow; this page uses lh-multi-reference (omit to infer from inputs: first_image-&gt;fl2v, image_urls-&gt;multi-reference, none-&gt;text-to-video; CF super-res / 4-image / flexible-multi-ref / MJ cannot be inferred and must be set explicitly) */
                public Builder workflow_id(String value) {
                    if (value != null) {
                        values.put("workflow_id", value);
                    }
                    return this;
                }

                /** Required. Text description (the new engine always requires prompt — including image-to-video and first/last-frame, e.g. "gentle camera push-in, soft light") Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Reference image URLs, up to 4 (alias: images) Required. */
                public Builder image_urls(List<?> value) {
                    if (value != null) {
                        values.put("image_urls", value);
                    }
                    return this;
                }

                /** Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (ratio x resolution tier determine the output size; see the size table) */
                public Builder ratio(String value) {
                    if (value != null) {
                        values.put("ratio", value);
                    }
                    return this;
                }

                /** Resolution tier (case-insensitive): 480P / 768P, default 768P; the unit price varies by tier — see the pricing page */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Duration (sec) integer 4~10, default 4 (alias: seconds) */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** Prompt enhancement (optional, boolean); defaults to on if omitted */
                public Builder prompt_enhance(boolean value) {
                    values.put("prompt_enhance", value);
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
                    RequestParams.require(values, "minimax/lh-multi-reference", "prompt", "image_urls");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * MiniMax — Multi-image Reference.
     *
     * <p><code>POST /v1/videos</code>
     */
    public static final class MinimaxMultiReference extends TaskCapability<MinimaxMultiReference.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("minimax/multi-reference", "POST", "/v1/videos").queryPath("/v1/videos/{id}");

        MinimaxMultiReference(HttpCore http) {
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

                /** Fixed minimax-h3 */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Workflow; 1 of 3 on this page: multi-reference / multi-reference-4 / mj. See the table below for what each does; omit it and inputs are inferred as multi-reference; the other values must be set explicitly */
                public Builder workflow_id(String value) {
                    if (value != null) {
                        values.put("workflow_id", value);
                    }
                    return this;
                }

                /** Required. Text description (the new engine always requires prompt — including image-to-video and first/last-frame, e.g. "gentle camera push-in, soft light") Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Reference image URLs, up to 9 (alias: images) Required. */
                public Builder image_urls(List<?> value) {
                    if (value != null) {
                        values.put("image_urls", value);
                    }
                    return this;
                }

                /** Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (ratio x resolution tier determine the output size; see the size table) */
                public Builder ratio(String value) {
                    if (value != null) {
                        values.put("ratio", value);
                    }
                    return this;
                }

                /** Resolution tier (case-insensitive): 480P / 768P / 1080P, default 1080P; the unit price varies by tier — see the pricing page */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Duration (sec) integer 4~15, default 4 (alias: seconds) */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** Reference video URLs, up to 3, as motion/style reference (aliases: reference_video (single) / video_urls / videos) */
                public Builder reference_videos(List<?> value) {
                    if (value != null) {
                        values.put("reference_videos", value);
                    }
                    return this;
                }

                /** Audio URLs, up to 3, for audio-guided generation (alias: reference_audios) */
                public Builder audio_urls(List<?> value) {
                    if (value != null) {
                        values.put("audio_urls", value);
                    }
                    return this;
                }

                /** Prompt enhancement (optional, boolean); defaults to on if omitted */
                public Builder prompt_enhance(boolean value) {
                    values.put("prompt_enhance", value);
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
                    RequestParams.require(values, "minimax/multi-reference", "prompt", "image_urls");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * MiniMax — Text to Video.
     *
     * <p><code>POST /v1/videos</code>
     */
    public static final class MinimaxTextToVideo extends TaskCapability<MinimaxTextToVideo.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("minimax/text-to-video", "POST", "/v1/videos").queryPath("/v1/videos/{id}");

        MinimaxTextToVideo(HttpCore http) {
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

                /** Fixed minimax-h3 */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Workflow; this page uses text-to-video (omit to infer from inputs: first_image-&gt;fl2v, image_urls-&gt;multi-reference, none-&gt;text-to-video; CF super-res / 4-image / flexible-multi-ref / MJ cannot be inferred and must be set explicitly) */
                public Builder workflow_id(String value) {
                    if (value != null) {
                        values.put("workflow_id", value);
                    }
                    return this;
                }

                /** Required. Text description (the new engine always requires prompt — including image-to-video and first/last-frame, e.g. "gentle camera push-in, soft light") Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (ratio x resolution tier determine the output size; see the size table) */
                public Builder ratio(String value) {
                    if (value != null) {
                        values.put("ratio", value);
                    }
                    return this;
                }

                /** Resolution tier (case-insensitive): 480P / 768P / 1080P, default 1080P; the unit price varies by tier — see the pricing page */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Duration (sec) integer 4~15, default 4 (alias: seconds) */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** Prompt enhancement (optional, boolean); defaults to on if omitted */
                public Builder prompt_enhance(boolean value) {
                    values.put("prompt_enhance", value);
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
                    RequestParams.require(values, "minimax/text-to-video", "prompt");
                    return new Request(values);
                }
            }
        }
    }

    public static final class MinimaxNs {
        private final MinimaxCf cf;
        private final MinimaxFl2v fl2v;
        private final MinimaxLhMultiReference lhMultiReference;
        private final MinimaxMultiReference multiReference;
        private final MinimaxTextToVideo textToVideo;

        MinimaxNs(HttpCore http) {
            this.cf = new MinimaxCf(http);
            this.fl2v = new MinimaxFl2v(http);
            this.lhMultiReference = new MinimaxLhMultiReference(http);
            this.multiReference = new MinimaxMultiReference(http);
            this.textToVideo = new MinimaxTextToVideo(http);
        }

        public MinimaxCf cf() {
            return cf;
        }

        public MinimaxFl2v fl2v() {
            return fl2v;
        }

        public MinimaxLhMultiReference lhMultiReference() {
            return lhMultiReference;
        }

        public MinimaxMultiReference multiReference() {
            return multiReference;
        }

        public MinimaxTextToVideo textToVideo() {
            return textToVideo;
        }
    }

    /**
     * PixVerse — Image / First-Last Frame Video.
     *
     * <p><code>POST /api/octoway/generator/pixverse</code>
     */
    public static final class PixverseImageToVideo extends TaskCapability<PixverseImageToVideo.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("pixverse/image-to-video", "POST", "/api/octoway/generator/pixverse").queryPath("/api/octoway/info/pixverse?id={id}");

        PixverseImageToVideo(HttpCore http) {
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

                /** Sub-model: pixverse-v5.6 / pixverse-v6 / pixverse-c1 (see the sub-model table below) Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Video description (optional; materials can drive generation) */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls Required. */
                public Builder firstFrameUrl(String value) {
                    if (value != null) {
                        values.put("firstFrameUrl", value);
                    }
                    return this;
                }

                /** Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition) */
                public Builder lastFrameUrl(String value) {
                    if (value != null) {
                        values.put("lastFrameUrl", value);
                    }
                    return this;
                }

                /** Negative prompt (optional) */
                public Builder negativePrompt(String value) {
                    if (value != null) {
                        values.put("negativePrompt", value);
                    }
                    return this;
                }

                /** Duration (sec), range depends on the sub-model (see table), default 5 */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Whether to generate audio, default false (only pixverse-v6 / pixverse-c1; billed at the audio tier) */
                public Builder generateAudio(boolean value) {
                    values.put("generateAudio", value);
                    return this;
                }

                /** Whether to auto-enhance the prompt (optional) */
                public Builder enhancePrompt(boolean value) {
                    values.put("enhancePrompt", value);
                    return this;
                }

                /** Random seed (optional) */
                public Builder seed(long value) {
                    values.put("seed", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnFirstFrame(boolean value) {
                    values.put("returnFirstFrame", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnLastFrame(boolean value) {
                    values.put("returnLastFrame", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnFrameAtSecond(double value) {
                    values.put("returnFrameAtSecond", value);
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
                    RequestParams.require(values, "pixverse/image-to-video", "model", "firstFrameUrl");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * PixVerse — Text to Video.
     *
     * <p><code>POST /api/octoway/generator/pixverse</code>
     */
    public static final class PixverseTextToVideo extends TaskCapability<PixverseTextToVideo.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("pixverse/text-to-video", "POST", "/api/octoway/generator/pixverse").queryPath("/api/octoway/info/pixverse?id={id}");

        PixverseTextToVideo(HttpCore http) {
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

                /** Sub-model: pixverse-v5.6 / pixverse-v6 / pixverse-c1 (see the sub-model table below) Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Video description (required for text-to-video) Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Negative prompt (optional) */
                public Builder negativePrompt(String value) {
                    if (value != null) {
                        values.put("negativePrompt", value);
                    }
                    return this;
                }

                /** Duration (sec), range depends on the sub-model (see table), default 5 */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Aspect ratio, e.g. 16:9 / 9:16 / 1:1 */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** Whether to generate audio, default false (only pixverse-v6 / pixverse-c1; billed at the audio tier) */
                public Builder generateAudio(boolean value) {
                    values.put("generateAudio", value);
                    return this;
                }

                /** Whether to auto-enhance the prompt (optional) */
                public Builder enhancePrompt(boolean value) {
                    values.put("enhancePrompt", value);
                    return this;
                }

                /** Random seed (optional) */
                public Builder seed(long value) {
                    values.put("seed", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnFirstFrame(boolean value) {
                    values.put("returnFirstFrame", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnLastFrame(boolean value) {
                    values.put("returnLastFrame", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnFrameAtSecond(double value) {
                    values.put("returnFrameAtSecond", value);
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
                    RequestParams.require(values, "pixverse/text-to-video", "model", "prompt");
                    return new Request(values);
                }
            }
        }
    }

    public static final class PixverseNs {
        private final PixverseImageToVideo imageToVideo;
        private final PixverseTextToVideo textToVideo;

        PixverseNs(HttpCore http) {
            this.imageToVideo = new PixverseImageToVideo(http);
            this.textToVideo = new PixverseTextToVideo(http);
        }

        public PixverseImageToVideo imageToVideo() {
            return imageToVideo;
        }

        public PixverseTextToVideo textToVideo() {
            return textToVideo;
        }
    }

    /**
     * Qwen Video — Image to Video.
     *
     * <p><code>POST /api/octoway/generator/qwen</code>
     */
    public static final class QwenVideoImageToVideo extends TaskCapability<QwenVideoImageToVideo.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("qwen-video/image-to-video", "POST", "/api/octoway/generator/qwen").queryPath("/api/octoway/info/qwen?id={id}");

        QwenVideoImageToVideo(HttpCore http) {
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

                /** wan2.7-i2v / wan2.5-i2v-preview (audio on by default) / happyhorse-1.0-i2v / happyhorse-1.1-i2v / wan3.0-video / wan3.0-video-prime (all-in-one: pass imageUrls for image-to-video, lastFrameUrl for keyframes) / vidu/viduq3-pro_img2video (account not enabled, currently unavailable) Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Input image URL(s), usually first image is used as the first frame. Note: jpg / png only, no webp. For wan2.7-i2v continuation the first item may be a .mp4/.mov clip. Required. */
                public Builder imageUrls(List<?> value) {
                    if (value != null) {
                        values.put("imageUrls", value);
                    }
                    return this;
                }

                /** Last frame URL (wan2.7-i2v first+last frame / continuation end frame) */
                public Builder lastFrameUrl(String value) {
                    if (value != null) {
                        values.put("lastFrameUrl", value);
                    }
                    return this;
                }

                /** Motion / camera prompt */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Duration in seconds, default 5, affects billing; wan2.5-preview only 5 / 10; happyhorse 3-15; wan3.0-video/prime 2-30 (pass -1 for smart duration) */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** Ratio / resolution mapping: 16:9 and 9:16 usually map to 1080P; 1:1 maps to 720P; 4:3/3:4 map to 480P */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** Generate video with audio when supported */
                public Builder audio(boolean value) {
                    values.put("audio", value);
                    return this;
                }

                /** Optional audio URL */
                public Builder audioUrl(String value) {
                    if (value != null) {
                        values.put("audioUrl", value);
                    }
                    return this;
                }

                /** Completion webhook URL */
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
                    RequestParams.require(values, "qwen-video/image-to-video", "model", "imageUrls");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Qwen Video — Reference to Video.
     *
     * <p><code>POST /api/octoway/generator/qwen</code>
     */
    public static final class QwenVideoReferenceToVideo extends TaskCapability<QwenVideoReferenceToVideo.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("qwen-video/reference-to-video", "POST", "/api/octoway/generator/qwen").queryPath("/api/octoway/info/qwen?id={id}");

        QwenVideoReferenceToVideo(HttpCore http) {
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

                /** wan2.7-r2v / happyhorse-1.0-r2v / happyhorse-1.1-r2v / wan3.0-video / wan3.0-video-prime (all-in-one: pass reference imageUrls for reference-to-video) Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Reference image URL(s). Note: jpg / png only, no webp. happyhorse accepts 1-9 images; reference the Nth with [Image N] in the prompt Required. */
                public Builder imageUrls(List<?> value) {
                    if (value != null) {
                        values.put("imageUrls", value);
                    }
                    return this;
                }

                /** Video prompt / guidance instruction */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Duration in seconds, default 5, affects billing; happyhorse 3-15; wan3.0-video/prime 2-30 (pass -1 for smart duration) */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** Ratio / resolution mapping; happyhorse also supports 4:5 / 5:4 / 9:21 / 21:9 */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** Completion webhook URL */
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
                    RequestParams.require(values, "qwen-video/reference-to-video", "model", "imageUrls");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Qwen Video — Text to Video.
     *
     * <p><code>POST /api/octoway/generator/qwen</code>
     */
    public static final class QwenVideoTextToVideo extends TaskCapability<QwenVideoTextToVideo.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("qwen-video/text-to-video", "POST", "/api/octoway/generator/qwen").queryPath("/api/octoway/info/qwen?id={id}");

        QwenVideoTextToVideo(HttpCore http) {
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

                /** wan2.7-t2v / wan2.5-t2v-preview / happyhorse-1.0-t2v / happyhorse-1.1-t2v / wan3.0-video / wan3.0-video-prime (all-in-one: no payload = text-to-video) Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Video prompt Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Duration in seconds, default 5, affects billing; wan2.5-preview supports only 5 / 10; wan3.0-video/prime 2-30 (pass -1 for smart duration) */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** Ratio / resolution mapping: 16:9 and 9:16 usually map to 1080P; 1:1 maps to 720P */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** Negative prompt */
                public Builder negativePrompt(String value) {
                    if (value != null) {
                        values.put("negativePrompt", value);
                    }
                    return this;
                }

                /** Whether to extend the prompt, default true */
                public Builder promptExtend(boolean value) {
                    values.put("promptExtend", value);
                    return this;
                }

                /** Optional audio URL when supported */
                public Builder audioUrl(String value) {
                    if (value != null) {
                        values.put("audioUrl", value);
                    }
                    return this;
                }

                /** Completion webhook URL */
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
                    RequestParams.require(values, "qwen-video/text-to-video", "model", "prompt");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Qwen Video — Video Editing.
     *
     * <p><code>POST /api/octoway/generator/qwen</code>
     */
    public static final class QwenVideoVideoEdit extends TaskCapability<QwenVideoVideoEdit.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("qwen-video/video-edit", "POST", "/api/octoway/generator/qwen").queryPath("/api/octoway/info/qwen?id={id}");

        QwenVideoVideoEdit(HttpCore http) {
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

                /** wan2.7-videoedit / happyhorse-1.0-video-edit Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Edit instruction Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** First item is the source video URL (required, 2-10s, mp4/mov, &lt;=100MB); the rest are reference images for local replacement (jpg/png; wan2.7 &lt;=4, happyhorse &lt;=5) */
                public Builder imageUrls(List<?> value) {
                    if (value != null) {
                        values.put("imageUrls", value);
                    }
                    return this;
                }

                /** Output duration in seconds; default = same as input, truncates only within [2,10]. Post-paid: final charge follows real usage, not this value */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** Ratio / resolution mapping */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** Completion webhook URL */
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
                    RequestParams.require(values, "qwen-video/video-edit", "model", "prompt");
                    return new Request(values);
                }
            }
        }
    }

    public static final class QwenVideoNs {
        private final QwenVideoImageToVideo imageToVideo;
        private final QwenVideoReferenceToVideo referenceToVideo;
        private final QwenVideoTextToVideo textToVideo;
        private final QwenVideoVideoEdit videoEdit;

        QwenVideoNs(HttpCore http) {
            this.imageToVideo = new QwenVideoImageToVideo(http);
            this.referenceToVideo = new QwenVideoReferenceToVideo(http);
            this.textToVideo = new QwenVideoTextToVideo(http);
            this.videoEdit = new QwenVideoVideoEdit(http);
        }

        public QwenVideoImageToVideo imageToVideo() {
            return imageToVideo;
        }

        public QwenVideoReferenceToVideo referenceToVideo() {
            return referenceToVideo;
        }

        public QwenVideoTextToVideo textToVideo() {
            return textToVideo;
        }

        public QwenVideoVideoEdit videoEdit() {
            return videoEdit;
        }
    }

    /**
     * Seedance 2 — First/Last Frame Video.
     *
     * <p><code>POST /api/octoway/generator/seedance2</code>
     */
    public static final class Seedance2Frames extends TaskCapability<Seedance2Frames.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("seedance2/frames", "POST", "/api/octoway/generator/seedance2").queryPath("/api/octoway/info/seedance2?id={id}");

        Seedance2Frames(HttpCore http) {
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

                /** Fixed seedance2 */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** First-frame image URL (required) Required. */
                public Builder firstFrameUrl(String value) {
                    if (value != null) {
                        values.put("firstFrameUrl", value);
                    }
                    return this;
                }

                /** Last-frame image URL (optional; produces a first-to-last transition) */
                public Builder lastFrameUrl(String value) {
                    if (value != null) {
                        values.put("lastFrameUrl", value);
                    }
                    return this;
                }

                /** Transition / camera description (optional) */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Duration (sec) 4-15, default 5 (alias duration) */
                public Builder seconds(long value) {
                    values.put("seconds", value);
                    return this;
                }

                /** Resolution 480p / 720p, default 720p */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Whether to generate audio, default false */
                public Builder generateAudio(boolean value) {
                    values.put("generateAudio", value);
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
                    RequestParams.require(values, "seedance2/frames", "firstFrameUrl");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Seedance 2 — Image to Video.
     *
     * <p><code>POST /api/octoway/generator/seedance2</code>
     */
    public static final class Seedance2ImageToVideo extends TaskCapability<Seedance2ImageToVideo.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("seedance2/image-to-video", "POST", "/api/octoway/generator/seedance2").queryPath("/api/octoway/info/seedance2?id={id}");

        Seedance2ImageToVideo(HttpCore http) {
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

                /** Fixed seedance2 */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Video description (optional for image-to-video) */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Reference image URL array (&lt;=2, must be publicly reachable) */
                public Builder imageUrls(List<?> value) {
                    if (value != null) {
                        values.put("imageUrls", value);
                    }
                    return this;
                }

                /** Duration (sec) 4-15, default 5 */
                public Builder seconds(long value) {
                    values.put("seconds", value);
                    return this;
                }

                /** Resolution 480p / 720p, default 720p */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Whether to generate audio, default false */
                public Builder generateAudio(boolean value) {
                    values.put("generateAudio", value);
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
     * Seedance 2 — Seedance 1.0 (Text / Image).
     *
     * <p><code>POST /api/octoway/generator/seedance2</code>
     */
    public static final class Seedance2Seedance10 extends TaskCapability<Seedance2Seedance10.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("seedance2/seedance-1.0", "POST", "/api/octoway/generator/seedance2").queryPath("/api/octoway/info/seedance2?id={id}");

        Seedance2Seedance10(HttpCore http) {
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

                /** Sub-model: seedance-1.0-pro / seedance-1.0-pro-fast Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Video description (required for text-to-video, optional with images) */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Duration (sec) 3-10, default 5 (alias duration) */
                public Builder seconds(long value) {
                    values.put("seconds", value);
                    return this;
                }

                /** 480P / 720P / 1080P / 2K / 4K, default 720P */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Aspect ratio, e.g. 16:9 / 9:16 / 1:1 (image mode follows the first frame) */
                public Builder ratio(String value) {
                    if (value != null) {
                        values.put("ratio", value);
                    }
                    return this;
                }

                /** Image mode: ≤2 images used as first / last frame in order (or pass firstFrameUrl / lastFrameUrl) */
                public Builder imageUrls(List<?> value) {
                    if (value != null) {
                        values.put("imageUrls", value);
                    }
                    return this;
                }

                /** First / last frame image URL (optional) */
                public Builder firstFrameUrl(String value) {
                    if (value != null) {
                        values.put("firstFrameUrl", value);
                    }
                    return this;
                }

                /** First / last frame image URL (optional) */
                public Builder lastFrameUrl(String value) {
                    if (value != null) {
                        values.put("lastFrameUrl", value);
                    }
                    return this;
                }

                /** Random seed (optional) */
                public Builder seed(long value) {
                    values.put("seed", value);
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
                    RequestParams.require(values, "seedance2/seedance-1.0", "model");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Seedance 2 — Text to Video.
     *
     * <p><code>POST /api/octoway/generator/seedance2</code>
     */
    public static final class Seedance2TextToVideo extends TaskCapability<Seedance2TextToVideo.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("seedance2/text-to-video", "POST", "/api/octoway/generator/seedance2").queryPath("/api/octoway/info/seedance2?id={id}");

        Seedance2TextToVideo(HttpCore http) {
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

                /** Fixed seedance2 (default) */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Video description Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Duration (sec) 4-15, default 5 (alias duration) */
                public Builder seconds(long value) {
                    values.put("seconds", value);
                    return this;
                }

                /** Resolution 480p / 720p, default 720p (1080p downgrades to 720p) */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Ratio auto / 21:9 / 16:9 / 4:3 / 1:1 / 3:4 / 9:16 (or use size) */
                public Builder ratio(String value) {
                    if (value != null) {
                        values.put("ratio", value);
                    }
                    return this;
                }

                /** Pixel size e.g. 1280x720 (or use ratio) */
                public Builder size(String value) {
                    if (value != null) {
                        values.put("size", value);
                    }
                    return this;
                }

                /** Whether to generate audio, default false */
                public Builder generateAudio(boolean value) {
                    values.put("generateAudio", value);
                    return this;
                }

                /** Random seed (optional) */
                public Builder seed(long value) {
                    values.put("seed", value);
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
                    RequestParams.require(values, "seedance2/text-to-video", "prompt");
                    return new Request(values);
                }
            }
        }
    }

    public static final class Seedance2Ns {
        private final Seedance2Frames frames;
        private final Seedance2ImageToVideo imageToVideo;
        private final Seedance2Seedance10 seedance10;
        private final Seedance2TextToVideo textToVideo;

        Seedance2Ns(HttpCore http) {
            this.frames = new Seedance2Frames(http);
            this.imageToVideo = new Seedance2ImageToVideo(http);
            this.seedance10 = new Seedance2Seedance10(http);
            this.textToVideo = new Seedance2TextToVideo(http);
        }

        public Seedance2Frames frames() {
            return frames;
        }

        public Seedance2ImageToVideo imageToVideo() {
            return imageToVideo;
        }

        public Seedance2Seedance10 seedance10() {
            return seedance10;
        }

        public Seedance2TextToVideo textToVideo() {
            return textToVideo;
        }
    }

    /**
     * Sora 2 — Image to Video.
     *
     * <p><code>POST /api/octoway/generator/sora2</code>
     */
    public static final class Sora2ImageToVideo extends TaskCapability<Sora2ImageToVideo.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("sora2/image-to-video", "POST", "/api/octoway/generator/sora2").queryPath("/api/octoway/info/sora2?id={id}");

        Sora2ImageToVideo(HttpCore http) {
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

                /** Fixed sora-2 */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Video description Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Input image URL Required. */
                public Builder url(String value) {
                    if (value != null) {
                        values.put("url", value);
                    }
                    return this;
                }

                /** Ratio 16:9 / 9:16 */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** Duration (sec) 4 / 8 / 12 */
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
                    RequestParams.require(values, "sora2/image-to-video", "prompt", "url");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Sora 2 — Text to Video.
     *
     * <p><code>POST /api/octoway/generator/sora2</code>
     */
    public static final class Sora2TextToVideo extends TaskCapability<Sora2TextToVideo.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("sora2/text-to-video", "POST", "/api/octoway/generator/sora2").queryPath("/api/octoway/info/sora2?id={id}");

        Sora2TextToVideo(HttpCore http) {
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

                /** Fixed sora-2 */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Video description Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Ratio 16:9 / 9:16, default 9:16 */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** Duration (sec) 4 / 8 / 12, default 8 */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** small / large (no billing impact) */
                public Builder size(String value) {
                    if (value != null) {
                        values.put("size", value);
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
                    RequestParams.require(values, "sora2/text-to-video", "prompt");
                    return new Request(values);
                }
            }
        }
    }

    public static final class Sora2Ns {
        private final Sora2ImageToVideo imageToVideo;
        private final Sora2TextToVideo textToVideo;

        Sora2Ns(HttpCore http) {
            this.imageToVideo = new Sora2ImageToVideo(http);
            this.textToVideo = new Sora2TextToVideo(http);
        }

        public Sora2ImageToVideo imageToVideo() {
            return imageToVideo;
        }

        public Sora2TextToVideo textToVideo() {
            return textToVideo;
        }
    }

    /**
     * Google Veo — Text to Video (Fast).
     *
     * <p><code>POST /api/octoway/generator/veo</code>
     */
    public static final class VeoFast extends TaskCapability<VeoFast.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("veo/fast", "POST", "/api/octoway/generator/veo").queryPath("/api/octoway/info/veo?id={id}");

        VeoFast(HttpCore http) {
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

                /** veo-3.1-fast Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Video description Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (each maps to a fixed resolution; see the size table; resolution auto-selected, no extra charge) */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** Duration (sec) 4 / 6 / 8, default 6 */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** 720P by default; true outputs 1080P (extra +20) */
                public Builder hd(boolean value) {
                    values.put("hd", value);
                    return this;
                }

                /** Translate the prompt, default false */
                public Builder enableTranslation(boolean value) {
                    values.put("enableTranslation", value);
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
                    RequestParams.require(values, "veo/fast", "model", "prompt");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Google Veo — First/Last Frame Video.
     *
     * <p><code>POST /api/octoway/generator/veo</code>
     */
    public static final class VeoFrames extends TaskCapability<VeoFrames.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("veo/frames", "POST", "/api/octoway/generator/veo").queryPath("/api/octoway/info/veo?id={id}");

        VeoFrames(HttpCore http) {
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

                /** veo-3.1 / veo-3.1-fast Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** First frame image URL Required. */
                public Builder firstFrameUrl(String value) {
                    if (value != null) {
                        values.put("firstFrameUrl", value);
                    }
                    return this;
                }

                /** Last frame image URL Required. */
                public Builder lastFrameUrl(String value) {
                    if (value != null) {
                        values.put("lastFrameUrl", value);
                    }
                    return this;
                }

                /** Transition description */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Duration (sec) 4 / 6 / 8 */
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
                    RequestParams.require(values, "veo/frames", "model", "firstFrameUrl", "lastFrameUrl");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Google Veo — Image to Video.
     *
     * <p><code>POST /api/octoway/generator/veo</code>
     */
    public static final class VeoImageToVideo extends TaskCapability<VeoImageToVideo.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("veo/image-to-video", "POST", "/api/octoway/generator/veo").queryPath("/api/octoway/info/veo?id={id}");

        VeoImageToVideo(HttpCore http) {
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

                /** veo-3.1-standard Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Input images (required) Required. */
                public Builder imageUrls(List<?> value) {
                    if (value != null) {
                        values.put("imageUrls", value);
                    }
                    return this;
                }

                /** Video description */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (each maps to a fixed resolution; see the size table; resolution auto-selected, no extra charge) */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** Duration (sec) 4 / 6 / 8, default 6 */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** Translate the prompt, default false */
                public Builder enableTranslation(boolean value) {
                    values.put("enableTranslation", value);
                    return this;
                }

                /** Extend the input image, default false */
                public Builder enableExtendImg(boolean value) {
                    values.put("enableExtendImg", value);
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
                    RequestParams.require(values, "veo/image-to-video", "model", "imageUrls");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Google Veo — Text to Video (Standard).
     *
     * <p><code>POST /api/octoway/generator/veo</code>
     */
    public static final class VeoTextToVideo extends TaskCapability<VeoTextToVideo.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("veo/text-to-video", "POST", "/api/octoway/generator/veo").queryPath("/api/octoway/info/veo?id={id}");

        VeoTextToVideo(HttpCore http) {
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

                /** veo-3.1 Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Video description Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (each maps to a fixed resolution; see the size table; resolution auto-selected, no extra charge) */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** Duration (sec) 4 / 6 / 8, default 6 */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** 1080P output (extra +20) */
                public Builder hd(boolean value) {
                    values.put("hd", value);
                    return this;
                }

                /** Translate the prompt, default false */
                public Builder enableTranslation(boolean value) {
                    values.put("enableTranslation", value);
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
                    RequestParams.require(values, "veo/text-to-video", "model", "prompt");
                    return new Request(values);
                }
            }
        }
    }

    public static final class VeoNs {
        private final VeoFast fast;
        private final VeoFrames frames;
        private final VeoImageToVideo imageToVideo;
        private final VeoTextToVideo textToVideo;

        VeoNs(HttpCore http) {
            this.fast = new VeoFast(http);
            this.frames = new VeoFrames(http);
            this.imageToVideo = new VeoImageToVideo(http);
            this.textToVideo = new VeoTextToVideo(http);
        }

        public VeoFast fast() {
            return fast;
        }

        public VeoFrames frames() {
            return frames;
        }

        public VeoImageToVideo imageToVideo() {
            return imageToVideo;
        }

        public VeoTextToVideo textToVideo() {
            return textToVideo;
        }
    }

    /**
     * Vidu — Image / First-Last Frame Video.
     *
     * <p><code>POST /api/octoway/generator/vidu</code>
     */
    public static final class ViduImageToVideo extends TaskCapability<ViduImageToVideo.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("vidu/image-to-video", "POST", "/api/octoway/generator/vidu").queryPath("/api/octoway/info/vidu?id={id}");

        ViduImageToVideo(HttpCore http) {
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

                /** Sub-model: vidu-q4-preview / vidu-q3-pro / vidu-q3-turbo / vidu-q2-pro / vidu-q2-turbo (see the sub-model table below) Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Video description (optional; materials can drive generation) */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls Required. */
                public Builder firstFrameUrl(String value) {
                    if (value != null) {
                        values.put("firstFrameUrl", value);
                    }
                    return this;
                }

                /** Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition) */
                public Builder lastFrameUrl(String value) {
                    if (value != null) {
                        values.put("lastFrameUrl", value);
                    }
                    return this;
                }

                /** Negative prompt (optional) */
                public Builder negativePrompt(String value) {
                    if (value != null) {
                        values.put("negativePrompt", value);
                    }
                    return this;
                }

                /** Duration (sec), range depends on the sub-model (see table), default 5 */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Whether to auto-enhance the prompt (optional) */
                public Builder enhancePrompt(boolean value) {
                    values.put("enhancePrompt", value);
                    return this;
                }

                /** Random seed (optional) */
                public Builder seed(long value) {
                    values.put("seed", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnFirstFrame(boolean value) {
                    values.put("returnFirstFrame", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnLastFrame(boolean value) {
                    values.put("returnLastFrame", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnFrameAtSecond(double value) {
                    values.put("returnFrameAtSecond", value);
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
                    RequestParams.require(values, "vidu/image-to-video", "model", "firstFrameUrl");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Vidu — Reference to Video.
     *
     * <p><code>POST /api/octoway/generator/vidu</code>
     */
    public static final class ViduReferenceToVideo extends TaskCapability<ViduReferenceToVideo.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("vidu/reference-to-video", "POST", "/api/octoway/generator/vidu").queryPath("/api/octoway/info/vidu?id={id}");

        ViduReferenceToVideo(HttpCore http) {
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

                /** Sub-model: vidu-q4-preview / vidu-q3 / vidu-q3-turbo / vidu-q3-mix / vidu-q3-ad / vidu-q3-drama / vidu-q2 / vidu-q2-pro (see the sub-model table below) Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Video description (optional; materials can drive generation) */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Reference image URL array (≤7, publicly reachable); send at least one of imageUrls / videoUrls */
                public Builder imageUrls(List<?> value) {
                    if (value != null) {
                        values.put("imageUrls", value);
                    }
                    return this;
                }

                /** Negative prompt (optional) */
                public Builder negativePrompt(String value) {
                    if (value != null) {
                        values.put("negativePrompt", value);
                    }
                    return this;
                }

                /** Duration (sec), range depends on the sub-model (see table), default 5 */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Aspect ratio, e.g. 16:9 / 9:16 / 1:1 */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** Whether to auto-enhance the prompt (optional) */
                public Builder enhancePrompt(boolean value) {
                    values.put("enhancePrompt", value);
                    return this;
                }

                /** Random seed (optional) */
                public Builder seed(long value) {
                    values.put("seed", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnFirstFrame(boolean value) {
                    values.put("returnFirstFrame", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnLastFrame(boolean value) {
                    values.put("returnLastFrame", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnFrameAtSecond(double value) {
                    values.put("returnFrameAtSecond", value);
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
                    RequestParams.require(values, "vidu/reference-to-video", "model");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Vidu — Text to Video.
     *
     * <p><code>POST /api/octoway/generator/vidu</code>
     */
    public static final class ViduTextToVideo extends TaskCapability<ViduTextToVideo.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("vidu/text-to-video", "POST", "/api/octoway/generator/vidu").queryPath("/api/octoway/info/vidu?id={id}");

        ViduTextToVideo(HttpCore http) {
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

                /** Sub-model: vidu-q3-pro / vidu-q3-turbo / vidu-q2 (see the sub-model table below) Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Video description (required for text-to-video) Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Negative prompt (optional) */
                public Builder negativePrompt(String value) {
                    if (value != null) {
                        values.put("negativePrompt", value);
                    }
                    return this;
                }

                /** Duration (sec), range depends on the sub-model (see table), default 5 */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Aspect ratio, e.g. 16:9 / 9:16 / 1:1 */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** Whether to auto-enhance the prompt (optional) */
                public Builder enhancePrompt(boolean value) {
                    values.put("enhancePrompt", value);
                    return this;
                }

                /** Random seed (optional) */
                public Builder seed(long value) {
                    values.put("seed", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnFirstFrame(boolean value) {
                    values.put("returnFirstFrame", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnLastFrame(boolean value) {
                    values.put("returnLastFrame", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnFrameAtSecond(double value) {
                    values.put("returnFrameAtSecond", value);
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
                    RequestParams.require(values, "vidu/text-to-video", "model", "prompt");
                    return new Request(values);
                }
            }
        }
    }

    public static final class ViduNs {
        private final ViduImageToVideo imageToVideo;
        private final ViduReferenceToVideo referenceToVideo;
        private final ViduTextToVideo textToVideo;

        ViduNs(HttpCore http) {
            this.imageToVideo = new ViduImageToVideo(http);
            this.referenceToVideo = new ViduReferenceToVideo(http);
            this.textToVideo = new ViduTextToVideo(http);
        }

        public ViduImageToVideo imageToVideo() {
            return imageToVideo;
        }

        public ViduReferenceToVideo referenceToVideo() {
            return referenceToVideo;
        }

        public ViduTextToVideo textToVideo() {
            return textToVideo;
        }
    }

    /**
     * Viral Clone — Motion clone.
     *
     * <p><code>POST /api/octoway/generator/viralclone</code>
     */
    public static final class ViralCloneMotion extends TaskCapability<ViralCloneMotion.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("viral-clone/motion", "POST", "/api/octoway/generator/viralclone").queryPath("/api/octoway/info/viralclone?id={id}");

        ViralCloneMotion(HttpCore http) {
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

                /** viral-clone-flash (advanced) / viral-clone-pro (pro) Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Clone type; motion on this page (defaults to script when omitted) */
                public Builder cloneMode(String value) {
                    if (value != null) {
                        values.put("cloneMode", value);
                    }
                    return this;
                }

                /** Viral reference video URL, exactly 1 (must be publicly accessible) Required. */
                public Builder videoUrls(List<?> value) {
                    if (value != null) {
                        values.put("videoUrls", value);
                    }
                    return this;
                }

                /** Use the reference video length (seconds, rounded up): the result follows the reference video; this is used for billing only. flash ≤15, pro ≤30 Required. */
                public Builder duration(double value) {
                    values.put("duration", value);
                    return this;
                }

                /** 720P (default) / 1080P */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** 9:16 / 16:9 / 3:4 / 4:3 / 1:1 / 21:9; pro also accepts adaptive (match the reference video). Omit to auto-pick 9:16 or 16:9 from the reference video */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** Extra requirements (optional), e.g. scene, mood, selling points */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Product image URLs (optional, ≤10); omit for non-commerce videos */
                public Builder imageUrls(List<?> value) {
                    if (value != null) {
                        values.put("imageUrls", value);
                    }
                    return this;
                }

                /** Product name (optional) */
                public Builder productName(String value) {
                    if (value != null) {
                        values.put("productName", value);
                    }
                    return this;
                }

                /** Selling-point description (optional) */
                public Builder productDescription(String value) {
                    if (value != null) {
                        values.put("productDescription", value);
                    }
                    return this;
                }

                /** Person reference images (optional, ≤10) to set the on-screen person */
                public Builder personaImages(List<?> value) {
                    if (value != null) {
                        values.put("personaImages", value);
                    }
                    return this;
                }

                /** Model gender: male / female / any */
                public Builder personaGender(String value) {
                    if (value != null) {
                        values.put("personaGender", value);
                    }
                    return this;
                }

                /** Age group: teenager / youth / middle_aged / senior */
                public Builder personaAge(String value) {
                    if (value != null) {
                        values.put("personaAge", value);
                    }
                    return this;
                }

                /** Appearance: caucasian / asian / latino / african / middle_eastern */
                public Builder personaEthnicity(String value) {
                    if (value != null) {
                        values.put("personaEthnicity", value);
                    }
                    return this;
                }

                /** Body type: slim / standard / athletic / chubby */
                public Builder personaBodyType(String value) {
                    if (value != null) {
                        values.put("personaBodyType", value);
                    }
                    return this;
                }

                /** Outfit reference images (motion clone only, ≤10). With several outfits they are applied in order as the reference video cuts between shots */
                public Builder outfitUrls(List<?> value) {
                    if (value != null) {
                        values.put("outfitUrls", value);
                    }
                    return this;
                }

                /** Background / scene reference images (motion clone only, ≤10) */
                public Builder backgroundUrls(List<?> value) {
                    if (value != null) {
                        values.put("backgroundUrls", value);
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
                    RequestParams.require(values, "viral-clone/motion", "model", "videoUrls", "duration");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Viral Clone — Script clone.
     *
     * <p><code>POST /api/octoway/generator/viralclone</code>
     */
    public static final class ViralCloneScript extends TaskCapability<ViralCloneScript.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("viral-clone/script", "POST", "/api/octoway/generator/viralclone").queryPath("/api/octoway/info/viralclone?id={id}");

        ViralCloneScript(HttpCore http) {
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

                /** viral-clone-flash (advanced) / viral-clone-pro (pro) Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Clone type; script on this page (defaults to script when omitted) */
                public Builder cloneMode(String value) {
                    if (value != null) {
                        values.put("cloneMode", value);
                    }
                    return this;
                }

                /** Viral reference video URL, exactly 1 (must be publicly accessible) Required. */
                public Builder videoUrls(List<?> value) {
                    if (value != null) {
                        values.put("videoUrls", value);
                    }
                    return this;
                }

                /** Product image URLs, 1-10 images Required. */
                public Builder imageUrls(List<?> value) {
                    if (value != null) {
                        values.put("imageUrls", value);
                    }
                    return this;
                }

                /** Output length in seconds: flash 2-15, pro 4-30. Also the billed seconds Required. */
                public Builder duration(double value) {
                    values.put("duration", value);
                    return this;
                }

                /** 720P (default) / 1080P */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** 9:16 / 16:9 / 3:4 / 4:3 / 1:1 / 21:9; pro also accepts adaptive (match the reference video). Omit to auto-pick 9:16 or 16:9 from the reference video */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** Extra requirements (optional), e.g. scene, mood, selling points */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Product name (optional) */
                public Builder productName(String value) {
                    if (value != null) {
                        values.put("productName", value);
                    }
                    return this;
                }

                /** Selling-point description (optional) */
                public Builder productDescription(String value) {
                    if (value != null) {
                        values.put("productDescription", value);
                    }
                    return this;
                }

                /** Person reference images (optional, ≤10) to set the on-screen person */
                public Builder personaImages(List<?> value) {
                    if (value != null) {
                        values.put("personaImages", value);
                    }
                    return this;
                }

                /** Model gender: male / female / any */
                public Builder personaGender(String value) {
                    if (value != null) {
                        values.put("personaGender", value);
                    }
                    return this;
                }

                /** Age group: teenager / youth / middle_aged / senior */
                public Builder personaAge(String value) {
                    if (value != null) {
                        values.put("personaAge", value);
                    }
                    return this;
                }

                /** Appearance: caucasian / asian / latino / african / middle_eastern */
                public Builder personaEthnicity(String value) {
                    if (value != null) {
                        values.put("personaEthnicity", value);
                    }
                    return this;
                }

                /** Body type: slim / standard / athletic / chubby */
                public Builder personaBodyType(String value) {
                    if (value != null) {
                        values.put("personaBodyType", value);
                    }
                    return this;
                }

                /** Voice-over language (script clone only): zh / en / ja / ko / es / pt / de / fr / it / pl / instrumental (no voice-over) */
                public Builder language(String value) {
                    if (value != null) {
                        values.put("language", value);
                    }
                    return this;
                }

                /** Target market (script clone only), affects localization: north_america / europe / china / japan / korea / sea / brazil */
                public Builder market(String value) {
                    if (value != null) {
                        values.put("market", value);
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
                    RequestParams.require(values, "viral-clone/script", "model", "videoUrls", "imageUrls", "duration");
                    return new Request(values);
                }
            }
        }
    }

    public static final class ViralCloneNs {
        private final ViralCloneMotion motion;
        private final ViralCloneScript script;

        ViralCloneNs(HttpCore http) {
            this.motion = new ViralCloneMotion(http);
            this.script = new ViralCloneScript(http);
        }

        public ViralCloneMotion motion() {
            return motion;
        }

        public ViralCloneScript script() {
            return script;
        }
    }

    /**
     * VPro Video — Image / First-Last Frame Video.
     *
     * <p><code>POST /api/octoway/generator/vpro</code>
     */
    public static final class VproImageToVideo extends TaskCapability<VproImageToVideo.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("vpro/image-to-video", "POST", "/api/octoway/generator/vpro").queryPath("/api/octoway/info/vpro?id={id}");

        VproImageToVideo(HttpCore http) {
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

                /** Sub-model: minimax-h3-v / seedance-2.0 / seedance-2.0-fast / seedance-2.5 (see the sub-model table below) Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Video description (optional; materials can drive generation) */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls Required. */
                public Builder firstFrameUrl(String value) {
                    if (value != null) {
                        values.put("firstFrameUrl", value);
                    }
                    return this;
                }

                /** Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition) */
                public Builder lastFrameUrl(String value) {
                    if (value != null) {
                        values.put("lastFrameUrl", value);
                    }
                    return this;
                }

                /** Negative prompt (optional) */
                public Builder negativePrompt(String value) {
                    if (value != null) {
                        values.put("negativePrompt", value);
                    }
                    return this;
                }

                /** Duration (sec), range depends on the sub-model (see table), default 5 */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Whether to auto-enhance the prompt (optional) */
                public Builder enhancePrompt(boolean value) {
                    values.put("enhancePrompt", value);
                    return this;
                }

                /** Random seed (optional) */
                public Builder seed(long value) {
                    values.put("seed", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnFirstFrame(boolean value) {
                    values.put("returnFirstFrame", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnLastFrame(boolean value) {
                    values.put("returnLastFrame", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnFrameAtSecond(double value) {
                    values.put("returnFrameAtSecond", value);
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
                    RequestParams.require(values, "vpro/image-to-video", "model", "firstFrameUrl");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * VPro Video — Reference to Video.
     *
     * <p><code>POST /api/octoway/generator/vpro</code>
     */
    public static final class VproReferenceToVideo extends TaskCapability<VproReferenceToVideo.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("vpro/reference-to-video", "POST", "/api/octoway/generator/vpro").queryPath("/api/octoway/info/vpro?id={id}");

        VproReferenceToVideo(HttpCore http) {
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

                /** Sub-model: minimax-h3-v / seedance-2.0 / seedance-2.0-fast / seedance-2.5 (see the sub-model table below) Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Video description (optional; materials can drive generation) */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Reference image URL array (≤7, publicly reachable); send at least one of imageUrls / videoUrls */
                public Builder imageUrls(List<?> value) {
                    if (value != null) {
                        values.put("imageUrls", value);
                    }
                    return this;
                }

                /** Negative prompt (optional) */
                public Builder negativePrompt(String value) {
                    if (value != null) {
                        values.put("negativePrompt", value);
                    }
                    return this;
                }

                /** Duration (sec), range depends on the sub-model (see table), default 5 */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Aspect ratio: 21:9 / 16:9 / 4:3 / 1:1 / 3:4 / 9:16 */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** Whether to auto-enhance the prompt (optional) */
                public Builder enhancePrompt(boolean value) {
                    values.put("enhancePrompt", value);
                    return this;
                }

                /** Random seed (optional) */
                public Builder seed(long value) {
                    values.put("seed", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnFirstFrame(boolean value) {
                    values.put("returnFirstFrame", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnLastFrame(boolean value) {
                    values.put("returnLastFrame", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnFrameAtSecond(double value) {
                    values.put("returnFrameAtSecond", value);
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
                    RequestParams.require(values, "vpro/reference-to-video", "model");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * VPro Video — Text to Video.
     *
     * <p><code>POST /api/octoway/generator/vpro</code>
     */
    public static final class VproTextToVideo extends TaskCapability<VproTextToVideo.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("vpro/text-to-video", "POST", "/api/octoway/generator/vpro").queryPath("/api/octoway/info/vpro?id={id}");

        VproTextToVideo(HttpCore http) {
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

                /** Sub-model: minimax-h3-v / seedance-2.0 / seedance-2.0-fast / seedance-2.5 (see the sub-model table below) Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Video description (required for text-to-video) Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Negative prompt (optional) */
                public Builder negativePrompt(String value) {
                    if (value != null) {
                        values.put("negativePrompt", value);
                    }
                    return this;
                }

                /** Duration (sec), range depends on the sub-model (see table), default 5 */
                public Builder duration(long value) {
                    values.put("duration", value);
                    return this;
                }

                /** 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Aspect ratio: 21:9 / 16:9 / 4:3 / 1:1 / 3:4 / 9:16 */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** Whether to auto-enhance the prompt (optional) */
                public Builder enhancePrompt(boolean value) {
                    values.put("enhancePrompt", value);
                    return this;
                }

                /** Random seed (optional) */
                public Builder seed(long value) {
                    values.put("seed", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnFirstFrame(boolean value) {
                    values.put("returnFirstFrame", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnLastFrame(boolean value) {
                    values.put("returnLastFrame", value);
                    return this;
                }

                /** Also return the first / last / given-second frame image of the result video (optional) */
                public Builder returnFrameAtSecond(double value) {
                    values.put("returnFrameAtSecond", value);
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
                    RequestParams.require(values, "vpro/text-to-video", "model", "prompt");
                    return new Request(values);
                }
            }
        }
    }

    public static final class VproNs {
        private final VproImageToVideo imageToVideo;
        private final VproReferenceToVideo referenceToVideo;
        private final VproTextToVideo textToVideo;

        VproNs(HttpCore http) {
            this.imageToVideo = new VproImageToVideo(http);
            this.referenceToVideo = new VproReferenceToVideo(http);
            this.textToVideo = new VproTextToVideo(http);
        }

        public VproImageToVideo imageToVideo() {
            return imageToVideo;
        }

        public VproReferenceToVideo referenceToVideo() {
            return referenceToVideo;
        }

        public VproTextToVideo textToVideo() {
            return textToVideo;
        }
    }
}
