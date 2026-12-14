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

/** <code>client.image()</code>: generated from the spec. */
@SuppressWarnings({"unused", "rawtypes"})
public final class ImageApi {
    private final HunyuanImageNs hunyuanImage;
    private final KlingImageNs klingImage;
    private final MingmouImageNs mingmouImage;
    private final MjNs mj;
    private final NanoNs nano;
    private final QwenNs qwen;
    private final SeedreamNs seedream;
    private final GptImageNs gptImage;
    private final ViduImageNs viduImage;

    /** Created by the client; not meant to be called directly. */
    public ImageApi(HttpCore http) {
        this.hunyuanImage = new HunyuanImageNs(http);
        this.klingImage = new KlingImageNs(http);
        this.mingmouImage = new MingmouImageNs(http);
        this.mj = new MjNs(http);
        this.nano = new NanoNs(http);
        this.qwen = new QwenNs(http);
        this.seedream = new SeedreamNs(http);
        this.gptImage = new GptImageNs(http);
        this.viduImage = new ViduImageNs(http);
    }

    public HunyuanImageNs hunyuanImage() {
        return hunyuanImage;
    }

    public KlingImageNs klingImage() {
        return klingImage;
    }

    public MingmouImageNs mingmouImage() {
        return mingmouImage;
    }

    public MjNs mj() {
        return mj;
    }

    public NanoNs nano() {
        return nano;
    }

    public QwenNs qwen() {
        return qwen;
    }

    public SeedreamNs seedream() {
        return seedream;
    }

    public GptImageNs gptImage() {
        return gptImage;
    }

    public ViduImageNs viduImage() {
        return viduImage;
    }

    /**
     * Tencent Hunyuan Image · 3D — 3D Model Generation.
     *
     * <p><code>POST /api/octoway/generator/hunyuan</code>
     */
    public static final class HunyuanImage3d extends TaskCapability<HunyuanImage3d.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("hunyuan-image/3d", "POST", "/api/octoway/generator/hunyuan").queryPath("/api/octoway/info/hunyuan?id={id}");

        HunyuanImage3d(HttpCore http) {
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

                /** hunyuan-3d-3.1 / hunyuan-3d-3.1-geometry Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Text description (or imageUrls) */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** A single reference image (array with 1 item; or prompt) */
                public Builder imageUrls(List<?> value) {
                    if (value != null) {
                        values.put("imageUrls", value);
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
                    RequestParams.require(values, "hunyuan-image/3d", "model");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Tencent Hunyuan Image · 3D — Reference to Image.
     *
     * <p><code>POST /api/octoway/generator/hunyuan</code>
     */
    public static final class HunyuanImageImageToImage extends TaskCapability<HunyuanImageImageToImage.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("hunyuan-image/image-to-image", "POST", "/api/octoway/generator/hunyuan").queryPath("/api/octoway/info/hunyuan?id={id}");

        HunyuanImageImageToImage(HttpCore http) {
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

                /** Sub-model: hunyuan-image-3.5-preview / hunyuan-image-3.0 Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Image description (optional) */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Reference image URL array (publicly reachable); limit per the table Required. */
                public Builder imageUrls(List<?> value) {
                    if (value != null) {
                        values.put("imageUrls", value);
                    }
                    return this;
                }

                /** Aspect ratio, e.g. 1:1 / 16:9 / 9:16 */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** Negative prompt / random seed / auto-enhance prompt (optional) */
                public Builder negativePrompt(String value) {
                    if (value != null) {
                        values.put("negativePrompt", value);
                    }
                    return this;
                }

                /** Negative prompt / random seed / auto-enhance prompt (optional) */
                public Builder seed(long value) {
                    values.put("seed", value);
                    return this;
                }

                /** Negative prompt / random seed / auto-enhance prompt (optional) */
                public Builder enhancePrompt(boolean value) {
                    values.put("enhancePrompt", value);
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
                    RequestParams.require(values, "hunyuan-image/image-to-image", "model", "imageUrls");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Tencent Hunyuan Image · 3D — Panorama.
     *
     * <p><code>POST /api/octoway/generator/hunyuan</code>
     */
    public static final class HunyuanImagePanorama extends TaskCapability<HunyuanImagePanorama.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("hunyuan-image/panorama", "POST", "/api/octoway/generator/hunyuan").queryPath("/api/octoway/info/hunyuan?id={id}");

        HunyuanImagePanorama(HttpCore http) {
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

                /** Fixed hunyuan-world-panorama-2.1 Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Scene description Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Negative prompt / random seed / auto-enhance prompt (optional) */
                public Builder negativePrompt(String value) {
                    if (value != null) {
                        values.put("negativePrompt", value);
                    }
                    return this;
                }

                /** Negative prompt / random seed / auto-enhance prompt (optional) */
                public Builder seed(long value) {
                    values.put("seed", value);
                    return this;
                }

                /** Negative prompt / random seed / auto-enhance prompt (optional) */
                public Builder enhancePrompt(boolean value) {
                    values.put("enhancePrompt", value);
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
                    RequestParams.require(values, "hunyuan-image/panorama", "model", "prompt");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Tencent Hunyuan Image · 3D — Text to Image.
     *
     * <p><code>POST /api/octoway/generator/hunyuan</code>
     */
    public static final class HunyuanImageTextToImage extends TaskCapability<HunyuanImageTextToImage.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("hunyuan-image/text-to-image", "POST", "/api/octoway/generator/hunyuan").queryPath("/api/octoway/info/hunyuan?id={id}");

        HunyuanImageTextToImage(HttpCore http) {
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

                /** Sub-model: hunyuan-image-3.5-preview / hunyuan-image-3.0 Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Image description Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Aspect ratio, e.g. 1:1 / 16:9 / 9:16 */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** Negative prompt / random seed / auto-enhance prompt (optional) */
                public Builder negativePrompt(String value) {
                    if (value != null) {
                        values.put("negativePrompt", value);
                    }
                    return this;
                }

                /** Negative prompt / random seed / auto-enhance prompt (optional) */
                public Builder seed(long value) {
                    values.put("seed", value);
                    return this;
                }

                /** Negative prompt / random seed / auto-enhance prompt (optional) */
                public Builder enhancePrompt(boolean value) {
                    values.put("enhancePrompt", value);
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
                    RequestParams.require(values, "hunyuan-image/text-to-image", "model", "prompt");
                    return new Request(values);
                }
            }
        }
    }

    public static final class HunyuanImageNs {
        private final HunyuanImage3d _3d;
        private final HunyuanImageImageToImage imageToImage;
        private final HunyuanImagePanorama panorama;
        private final HunyuanImageTextToImage textToImage;

        HunyuanImageNs(HttpCore http) {
            this._3d = new HunyuanImage3d(http);
            this.imageToImage = new HunyuanImageImageToImage(http);
            this.panorama = new HunyuanImagePanorama(http);
            this.textToImage = new HunyuanImageTextToImage(http);
        }

        public HunyuanImage3d _3d() {
            return _3d;
        }

        public HunyuanImageImageToImage imageToImage() {
            return imageToImage;
        }

        public HunyuanImagePanorama panorama() {
            return panorama;
        }

        public HunyuanImageTextToImage textToImage() {
            return textToImage;
        }
    }

    /**
     * Kling Image — Reference to Image.
     *
     * <p><code>POST /api/octoway/generator/kling</code>
     */
    public static final class KlingImageImageToImage extends TaskCapability<KlingImageImageToImage.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("kling-image/image-to-image", "POST", "/api/octoway/generator/kling").queryPath("/api/octoway/info/kling?id={id}");

        KlingImageImageToImage(HttpCore http) {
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

                /** Sub-model: kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1 Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Image description (optional) */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Reference image URL array (publicly reachable); limit per the table Required. */
                public Builder imageUrls(List<?> value) {
                    if (value != null) {
                        values.put("imageUrls", value);
                    }
                    return this;
                }

                /** 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1 (others use the default output and reject it) */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Aspect ratio, e.g. 1:1 / 16:9 / 9:16 */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** Number of images 1-9, billed per image, default 1 (only kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1) */
                public Builder numImages(long value) {
                    values.put("numImages", value);
                    return this;
                }

                /** Negative prompt / random seed / auto-enhance prompt (optional) */
                public Builder negativePrompt(String value) {
                    if (value != null) {
                        values.put("negativePrompt", value);
                    }
                    return this;
                }

                /** Negative prompt / random seed / auto-enhance prompt (optional) */
                public Builder seed(long value) {
                    values.put("seed", value);
                    return this;
                }

                /** Negative prompt / random seed / auto-enhance prompt (optional) */
                public Builder enhancePrompt(boolean value) {
                    values.put("enhancePrompt", value);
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
                    RequestParams.require(values, "kling-image/image-to-image", "model", "imageUrls");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Kling Image — Text to Image.
     *
     * <p><code>POST /api/octoway/generator/kling</code>
     */
    public static final class KlingImageTextToImage extends TaskCapability<KlingImageTextToImage.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("kling-image/text-to-image", "POST", "/api/octoway/generator/kling").queryPath("/api/octoway/info/kling?id={id}");

        KlingImageTextToImage(HttpCore http) {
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

                /** Sub-model: kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1 Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Image description Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1 (others use the default output and reject it) */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Aspect ratio, e.g. 1:1 / 16:9 / 9:16 */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** Number of images 1-9, billed per image, default 1 (only kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1) */
                public Builder numImages(long value) {
                    values.put("numImages", value);
                    return this;
                }

                /** Negative prompt / random seed / auto-enhance prompt (optional) */
                public Builder negativePrompt(String value) {
                    if (value != null) {
                        values.put("negativePrompt", value);
                    }
                    return this;
                }

                /** Negative prompt / random seed / auto-enhance prompt (optional) */
                public Builder seed(long value) {
                    values.put("seed", value);
                    return this;
                }

                /** Negative prompt / random seed / auto-enhance prompt (optional) */
                public Builder enhancePrompt(boolean value) {
                    values.put("enhancePrompt", value);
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
                    RequestParams.require(values, "kling-image/text-to-image", "model", "prompt");
                    return new Request(values);
                }
            }
        }
    }

    public static final class KlingImageNs {
        private final KlingImageImageToImage imageToImage;
        private final KlingImageTextToImage textToImage;

        KlingImageNs(HttpCore http) {
            this.imageToImage = new KlingImageImageToImage(http);
            this.textToImage = new KlingImageTextToImage(http);
        }

        public KlingImageImageToImage imageToImage() {
            return imageToImage;
        }

        public KlingImageTextToImage textToImage() {
            return textToImage;
        }
    }

    /**
     * Tencent Mingmou Image — Text to Image.
     *
     * <p><code>POST /api/octoway/generator/mingmou</code>
     */
    public static final class MingmouImageTextToImage extends TaskCapability<MingmouImageTextToImage.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("mingmou-image/text-to-image", "POST", "/api/octoway/generator/mingmou").queryPath("/api/octoway/info/mingmou?id={id}");

        MingmouImageTextToImage(HttpCore http) {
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

                /** Sub-model: mingmou-image-1.0 Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Image description Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Aspect ratio, e.g. 1:1 / 16:9 / 9:16 */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** Negative prompt / random seed / auto-enhance prompt (optional) */
                public Builder negativePrompt(String value) {
                    if (value != null) {
                        values.put("negativePrompt", value);
                    }
                    return this;
                }

                /** Negative prompt / random seed / auto-enhance prompt (optional) */
                public Builder seed(long value) {
                    values.put("seed", value);
                    return this;
                }

                /** Negative prompt / random seed / auto-enhance prompt (optional) */
                public Builder enhancePrompt(boolean value) {
                    values.put("enhancePrompt", value);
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
                    RequestParams.require(values, "mingmou-image/text-to-image", "model", "prompt");
                    return new Request(values);
                }
            }
        }
    }

    public static final class MingmouImageNs {
        private final MingmouImageTextToImage textToImage;

        MingmouImageNs(HttpCore http) {
            this.textToImage = new MingmouImageTextToImage(http);
        }

        public MingmouImageTextToImage textToImage() {
            return textToImage;
        }
    }

    /**
     * Midjourney — Text to Image.
     *
     * <p><code>POST /api/octoway/generator/mj</code>
     */
    public static final class MjTextToImage extends TaskCapability<MjTextToImage.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("mj/text-to-image", "POST", "/api/octoway/generator/mj").queryPath("/api/octoway/info/mj?id={id}");

        MjTextToImage(HttpCore http) {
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

                /** Sub-model: mj-v8.2 / mj-v8.1 / mj-v7 / mj-niji7 Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Image description Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Aspect ratio, e.g. 1:1 / 16:9 / 9:16 */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** Negative prompt / random seed / auto-enhance prompt (optional) */
                public Builder negativePrompt(String value) {
                    if (value != null) {
                        values.put("negativePrompt", value);
                    }
                    return this;
                }

                /** Negative prompt / random seed / auto-enhance prompt (optional) */
                public Builder seed(long value) {
                    values.put("seed", value);
                    return this;
                }

                /** Negative prompt / random seed / auto-enhance prompt (optional) */
                public Builder enhancePrompt(boolean value) {
                    values.put("enhancePrompt", value);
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
                    RequestParams.require(values, "mj/text-to-image", "model", "prompt");
                    return new Request(values);
                }
            }
        }
    }

    public static final class MjNs {
        private final MjTextToImage textToImage;

        MjNs(HttpCore http) {
            this.textToImage = new MjTextToImage(http);
        }

        public MjTextToImage textToImage() {
            return textToImage;
        }
    }

    /**
     * Nano Banana — Image to Image.
     *
     * <p><code>POST /api/octoway/generator/nano</code>
     */
    public static final class NanoImageToImage extends TaskCapability<NanoImageToImage.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("nano/image-to-image", "POST", "/api/octoway/generator/nano").queryPath("/api/octoway/info/nano?id={id}");

        NanoImageToImage(HttpCore http) {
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

                /** Same as above */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Image description Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Reference image URL(s) Required. */
                public Builder filesUrl(List<?> value) {
                    if (value != null) {
                        values.put("filesUrl", value);
                    }
                    return this;
                }

                /** Number of images 1-4 */
                public Builder numImages(long value) {
                    values.put("numImages", value);
                    return this;
                }

                /** Output ratio */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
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
                    RequestParams.require(values, "nano/image-to-image", "prompt", "filesUrl");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Nano Banana — Synchronous call (Gemini protocol).
     *
     * <p><code>POST /v1beta/models/{model}:generateContent</code>
     */
    public static final class NanoSyncCall extends DirectCapability<NanoSyncCall.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("nano/sync-call", "POST", "/v1beta/models/{model}:generateContent").pathVars("model");

        NanoSyncCall(HttpCore http) {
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

                /** Model id in the URL path (tier mapping): gemini-2.5-flash-image (Nano, 1K) / gemini-3-pro-image-preview (Nano Pro, 1K/2K/4K) / gemini-3.1-flash-image-preview (Nano 2, 1K/2K/4K) Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Native Gemini contents array; each item has role and parts[]. Text-to-image usually needs a single role="user" item. Required. */
                public Builder contents(List<?> value) {
                    if (value != null) {
                        values.put("contents", value);
                    }
                    return this;
                }

                /** Generation config object; see the sub-fields below Required. */
                public Builder generationConfig(Map<String, ?> value) {
                    if (value != null) {
                        values.put("generationConfig", value);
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
                    RequestParams.require(values, "nano/sync-call", "model", "contents", "generationConfig");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Nano Banana — multipart form upload (text-to-image / image-to-image).
     *
     * <p><code>POST /v1beta/models/{model}:generateContent</code>
     */
    public static final class NanoSyncCallMultipart extends DirectCapability<NanoSyncCallMultipart.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("nano/sync-call#multipart", "POST", "/v1beta/models/{model}:generateContent").multipart().pathVars("model");

        NanoSyncCallMultipart(HttpCore http) {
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

                /** Model id in the URL path (tier mapping): gemini-2.5-flash-image (Nano, 1K) / gemini-3-pro-image-preview (Nano Pro, 1K/2K/4K) / gemini-3.1-flash-image-preview (Nano 2). model comes from the URL path only, never a form field. Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Text prompt: describes the image for text-to-image, or the edit instruction for image-to-image Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Reference image file (for image-to-image). Repeat the field for up to 4 images: -F image=&#64;a.png -F image=&#64;b.png; omit for text-to-image. png / jpg / webp */
                public Builder image(Upload value) {
                    if (value != null) {
                        values.put("image", value);
                    }
                    return this;
                }

                /** Number of images, max 4 (maps to generationConfig.candidateCount), default 1; charged per image (xN) and settled by the number of successful images */
                public Builder n(double value) {
                    values.put("n", value);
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
                    RequestParams.require(values, "nano/sync-call#multipart", "model", "prompt");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Nano Banana — Text to Image.
     *
     * <p><code>POST /api/octoway/generator/nano</code>
     */
    public static final class NanoTextToImage extends TaskCapability<NanoTextToImage.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("nano/text-to-image", "POST", "/api/octoway/generator/nano").queryPath("/api/octoway/info/nano?id={id}");

        NanoTextToImage(HttpCore http) {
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

                /** nano-banana / -pro / -2 / -2.1 / -3, default nano-banana */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Image description Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Number of images 1-4, default 1 */
                public Builder numImages(long value) {
                    values.put("numImages", value);
                    return this;
                }

                /** Output ratio (banana/pro: 21:9 1:1 4:3 3:2 2:3 5:4 4:5 3:4 16:9 9:16 auto; nano-banana-2 / nano-banana-2.1 / nano-banana-3 also 1:4 1:8 4:1 8:1, and on nano-banana-2.1 / nano-banana-3 those four are 1K only) */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** Resolution: 1K / 2K / 4K, default 1K (nano-banana standard is 1K only; nano-banana-pro / nano-banana-2 / nano-banana-2.1 / nano-banana-3 support 2K/4K) */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Output format (optional) */
                public Builder outputFormat(String value) {
                    if (value != null) {
                        values.put("outputFormat", value);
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
                    RequestParams.require(values, "nano/text-to-image", "prompt");
                    return new Request(values);
                }
            }
        }
    }

    public static final class NanoNs {
        private final NanoImageToImage imageToImage;
        private final NanoSyncCall syncCall;
        private final NanoSyncCallMultipart syncCallMultipart;
        private final NanoTextToImage textToImage;

        NanoNs(HttpCore http) {
            this.imageToImage = new NanoImageToImage(http);
            this.syncCall = new NanoSyncCall(http);
            this.syncCallMultipart = new NanoSyncCallMultipart(http);
            this.textToImage = new NanoTextToImage(http);
        }

        public NanoImageToImage imageToImage() {
            return imageToImage;
        }

        public NanoSyncCall syncCall() {
            return syncCall;
        }

        public NanoSyncCallMultipart syncCallMultipart() {
            return syncCallMultipart;
        }

        public NanoTextToImage textToImage() {
            return textToImage;
        }
    }

    /**
     * Qwen Image — Image Editing.
     *
     * <p><code>POST /api/octoway/generator/qwen</code>
     */
    public static final class QwenImageEdit extends TaskCapability<QwenImageEdit.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("qwen/image-edit", "POST", "/api/octoway/generator/qwen").queryPath("/api/octoway/info/qwen?id={id}");

        QwenImageEdit(HttpCore http) {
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

                /** qwen-image-edit-plus / wan2.5-i2i-preview Required. */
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

                /** Image URL(s) to edit Required. */
                public Builder imageUrls(List<?> value) {
                    if (value != null) {
                        values.put("imageUrls", value);
                    }
                    return this;
                }

                /** Output ratio */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** Number of images, default 1 */
                public Builder numImages(long value) {
                    values.put("numImages", value);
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
                    RequestParams.require(values, "qwen/image-edit", "model", "prompt", "imageUrls");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Qwen Image — Text to Image.
     *
     * <p><code>POST /api/octoway/generator/qwen</code>
     */
    public static final class QwenTextToImage extends TaskCapability<QwenTextToImage.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("qwen/text-to-image", "POST", "/api/octoway/generator/qwen").queryPath("/api/octoway/info/qwen?id={id}");

        QwenTextToImage(HttpCore http) {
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

                /** qwen-image / qwen-image-plus / qwen-image-2.0 / qwen-image-2.0-pro / qwen-image-max / qwen-image-plus-2026-01-09 / wan2.7-image / wan2.7-image-pro / wan2.5-t2i-preview Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Image description Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Output ratio: 1:1 / 16:9 / 9:16 / 4:3 / 3:4 / 2:3 / 3:2 / 21:9 */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** Number of images, default 1 (affects billing) */
                public Builder numImages(long value) {
                    values.put("numImages", value);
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
                    RequestParams.require(values, "qwen/text-to-image", "model", "prompt");
                    return new Request(values);
                }
            }
        }
    }

    public static final class QwenNs {
        private final QwenImageEdit imageEdit;
        private final QwenTextToImage textToImage;

        QwenNs(HttpCore http) {
            this.imageEdit = new QwenImageEdit(http);
            this.textToImage = new QwenTextToImage(http);
        }

        public QwenImageEdit imageEdit() {
            return imageEdit;
        }

        public QwenTextToImage textToImage() {
            return textToImage;
        }
    }

    /**
     * Seedream — Reference to Image.
     *
     * <p><code>POST /api/octoway/generator/seedream</code>
     */
    public static final class SeedreamImageToImage extends TaskCapability<SeedreamImageToImage.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("seedream/image-to-image", "POST", "/api/octoway/generator/seedream").queryPath("/api/octoway/info/seedream?id={id}");

        SeedreamImageToImage(HttpCore http) {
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

                /** Sub-model: seedream-5.0-pro / seedream-5.0-lite / seedream-4.5 / seedream-4.0 Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Image description (optional) */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Reference image URL array (publicly reachable); limit per the table Required. */
                public Builder imageUrls(List<?> value) {
                    if (value != null) {
                        values.put("imageUrls", value);
                    }
                    return this;
                }

                /** 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by seedream-5.0-pro / seedream-5.0-lite / seedream-4.5 / seedream-4.0 (others use the default output and reject it) */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Aspect ratio, e.g. 1:1 / 16:9 / 9:16 */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** Negative prompt / random seed / auto-enhance prompt (optional) */
                public Builder negativePrompt(String value) {
                    if (value != null) {
                        values.put("negativePrompt", value);
                    }
                    return this;
                }

                /** Negative prompt / random seed / auto-enhance prompt (optional) */
                public Builder seed(long value) {
                    values.put("seed", value);
                    return this;
                }

                /** Negative prompt / random seed / auto-enhance prompt (optional) */
                public Builder enhancePrompt(boolean value) {
                    values.put("enhancePrompt", value);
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
                    RequestParams.require(values, "seedream/image-to-image", "model", "imageUrls");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Seedream — Text to Image.
     *
     * <p><code>POST /api/octoway/generator/seedream</code>
     */
    public static final class SeedreamTextToImage extends TaskCapability<SeedreamTextToImage.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("seedream/text-to-image", "POST", "/api/octoway/generator/seedream").queryPath("/api/octoway/info/seedream?id={id}");

        SeedreamTextToImage(HttpCore http) {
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

                /** Sub-model: seedream-5.0-pro / seedream-5.0-lite / seedream-4.5 / seedream-4.0 Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Image description Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by seedream-5.0-pro / seedream-5.0-lite / seedream-4.5 / seedream-4.0 (others use the default output and reject it) */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Aspect ratio, e.g. 1:1 / 16:9 / 9:16 */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** Negative prompt / random seed / auto-enhance prompt (optional) */
                public Builder negativePrompt(String value) {
                    if (value != null) {
                        values.put("negativePrompt", value);
                    }
                    return this;
                }

                /** Negative prompt / random seed / auto-enhance prompt (optional) */
                public Builder seed(long value) {
                    values.put("seed", value);
                    return this;
                }

                /** Negative prompt / random seed / auto-enhance prompt (optional) */
                public Builder enhancePrompt(boolean value) {
                    values.put("enhancePrompt", value);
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
                    RequestParams.require(values, "seedream/text-to-image", "model", "prompt");
                    return new Request(values);
                }
            }
        }
    }

    public static final class SeedreamNs {
        private final SeedreamImageToImage imageToImage;
        private final SeedreamTextToImage textToImage;

        SeedreamNs(HttpCore http) {
            this.imageToImage = new SeedreamImageToImage(http);
            this.textToImage = new SeedreamTextToImage(http);
        }

        public SeedreamImageToImage imageToImage() {
            return imageToImage;
        }

        public SeedreamTextToImage textToImage() {
            return textToImage;
        }
    }

    /**
     * GPT-Image — Image to Image.
     *
     * <p><code>POST /api/octoway/generator/gpt-image</code>
     */
    public static final class GptImageImageToImage extends TaskCapability<GptImageImageToImage.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("sora/image-to-image", "POST", "/api/octoway/generator/gpt-image").queryPath("/api/octoway/info/gpt-image?id={id}");

        GptImageImageToImage(HttpCore http) {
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

                /** gpt-image-1 / gpt-image-1.5 / gpt-image-2 / gpt-image-2.5-flare / gpt-image-2.5-sunburst Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Image description (1–4000 chars) Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Reference image URL(s) Required. */
                public Builder filesUrl(List<?> value) {
                    if (value != null) {
                        values.put("filesUrl", value);
                    }
                    return this;
                }

                /** Prefer official pixel sizes (default 1024x1024). Square 1024x1024 / 2048x2048(2K); landscape 1536x1024 / 1792x1024 / 1920x1080 / 2048x1152(2K) / 3840x2160(4K); portrait 1024x1536 / 1024x1792 / 1080x1920 / 2160x3840(4K). Ratio aliases 1:1 / 2:3 / 3:2 / 16:9 / 9:16 are legacy-only (not recommended); invalid/missing falls back to 1024x1024 */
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
                    RequestParams.require(values, "sora/image-to-image", "model", "prompt", "filesUrl");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * GPT-Image — Synchronous call (GPT-Image).
     *
     * <p><code>POST /v1/images/generations</code>
     */
    public static final class GptImageSyncCall extends DirectCapability<GptImageSyncCall.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("sora/sync-call", "POST", "/v1/images/generations");

        GptImageSyncCall(HttpCore http) {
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

                /** gpt-image-1 / gpt-image-1.5 / gpt-image-2 / gpt-image-2.5-flare / gpt-image-2.5-sunburst Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Image description Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Output size (official pixels, default 1024x1024) */
                public Builder size(String value) {
                    if (value != null) {
                        values.put("size", value);
                    }
                    return this;
                }

                /** url (a stable, long-lived link on our CDN — it does not expire shortly after generation) or b64_json (inline image data; gpt-image-1 often returns this) */
                public Builder response_format(String value) {
                    if (value != null) {
                        values.put("response_format", value);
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
                    RequestParams.require(values, "sora/sync-call", "model", "prompt");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * GPT-Image — Image-to-image (edits).
     *
     * <p><code>POST /v1/images/edits</code>
     */
    public static final class GptImageSyncCallEdits extends DirectCapability<GptImageSyncCallEdits.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("sora/sync-call#edits", "POST", "/v1/images/edits").multipart().formName("image", "image[]");

        GptImageSyncCallEdits(HttpCore http) {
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

                /** gpt-image-1 / gpt-image-1.5 / gpt-image-2 / gpt-image-2.5-flare / gpt-image-2.5-sunburst Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Reference image file(s) (repeat the image[] field for multiple). png / jpg / webp Required. */
                public Builder image(Upload... value) {
                    if (value != null) {
                        values.put("image", Arrays.asList(value));
                    }
                    return this;
                }

                /** Edit / redraw description Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Optional. Inpainting mask (transparent area = region to redraw); must match the reference image size */
                public Builder mask(Upload value) {
                    if (value != null) {
                        values.put("mask", value);
                    }
                    return this;
                }

                /** Output size (official pixels, default 1024x1024) */
                public Builder size(String value) {
                    if (value != null) {
                        values.put("size", value);
                    }
                    return this;
                }

                /** url (our CDN link) or b64_json (inline image data) */
                public Builder response_format(String value) {
                    if (value != null) {
                        values.put("response_format", value);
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
                    RequestParams.require(values, "sora/sync-call#edits", "model", "image", "prompt");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * GPT-Image — Image variations.
     *
     * <p><code>POST /v1/images/variations</code>
     */
    public static final class GptImageSyncCallVariations extends DirectCapability<GptImageSyncCallVariations.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("sora/sync-call#variations", "POST", "/v1/images/variations").multipart().formName("image", "image[]");

        GptImageSyncCallVariations(HttpCore http) {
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

                /** gpt-image-1 / gpt-image-1.5 / gpt-image-2 / gpt-image-2.5-flare / gpt-image-2.5-sunburst Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Reference image file (single). png / jpg / webp Required. */
                public Builder image(Upload... value) {
                    if (value != null) {
                        values.put("image", Arrays.asList(value));
                    }
                    return this;
                }

                /** Output size (official pixels, default 1024x1024) */
                public Builder size(String value) {
                    if (value != null) {
                        values.put("size", value);
                    }
                    return this;
                }

                /** url (our CDN link) or b64_json (inline image data) */
                public Builder response_format(String value) {
                    if (value != null) {
                        values.put("response_format", value);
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
                    RequestParams.require(values, "sora/sync-call#variations", "model", "image");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * GPT-Image — Text to Image.
     *
     * <p><code>POST /api/octoway/generator/gpt-image</code>
     */
    public static final class GptImageTextToImage extends TaskCapability<GptImageTextToImage.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("sora/text-to-image", "POST", "/api/octoway/generator/gpt-image").queryPath("/api/octoway/info/gpt-image?id={id}");

        GptImageTextToImage(HttpCore http) {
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

                /** gpt-image-1 / gpt-image-1.5 / gpt-image-2 / gpt-image-2.5-flare / gpt-image-2.5-sunburst Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Image description (1–4000 chars) Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Prefer official pixel sizes (default 1024x1024). Square 1024x1024 / 2048x2048(2K); landscape 1536x1024 / 1792x1024 / 1920x1080 / 2048x1152(2K) / 3840x2160(4K); portrait 1024x1536 / 1024x1792 / 1080x1920 / 2160x3840(4K). Ratio aliases 1:1 / 2:3 / 3:2 / 16:9 / 9:16 are legacy-only (not recommended); invalid/missing falls back to 1024x1024 */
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
                    RequestParams.require(values, "sora/text-to-image", "model", "prompt");
                    return new Request(values);
                }
            }
        }
    }

    public static final class GptImageNs {
        private final GptImageImageToImage imageToImage;
        private final GptImageSyncCall syncCall;
        private final GptImageSyncCallEdits syncCallEdits;
        private final GptImageSyncCallVariations syncCallVariations;
        private final GptImageTextToImage textToImage;

        GptImageNs(HttpCore http) {
            this.imageToImage = new GptImageImageToImage(http);
            this.syncCall = new GptImageSyncCall(http);
            this.syncCallEdits = new GptImageSyncCallEdits(http);
            this.syncCallVariations = new GptImageSyncCallVariations(http);
            this.textToImage = new GptImageTextToImage(http);
        }

        public GptImageImageToImage imageToImage() {
            return imageToImage;
        }

        public GptImageSyncCall syncCall() {
            return syncCall;
        }

        public GptImageSyncCallEdits syncCallEdits() {
            return syncCallEdits;
        }

        public GptImageSyncCallVariations syncCallVariations() {
            return syncCallVariations;
        }

        public GptImageTextToImage textToImage() {
            return textToImage;
        }
    }

    /**
     * Vidu Image — Reference to Image.
     *
     * <p><code>POST /api/octoway/generator/vidu</code>
     */
    public static final class ViduImageImageToImage extends TaskCapability<ViduImageImageToImage.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("vidu-image/image-to-image", "POST", "/api/octoway/generator/vidu").queryPath("/api/octoway/info/vidu?id={id}");

        ViduImageImageToImage(HttpCore http) {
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

                /** Sub-model: vidu-image-q2 Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Image description (optional) */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** Reference image URL array (publicly reachable); limit per the table Required. */
                public Builder imageUrls(List<?> value) {
                    if (value != null) {
                        values.put("imageUrls", value);
                    }
                    return this;
                }

                /** 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by vidu-image-q2 (others use the default output and reject it) */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Aspect ratio, e.g. 1:1 / 16:9 / 9:16 */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** Negative prompt / random seed / auto-enhance prompt (optional) */
                public Builder negativePrompt(String value) {
                    if (value != null) {
                        values.put("negativePrompt", value);
                    }
                    return this;
                }

                /** Negative prompt / random seed / auto-enhance prompt (optional) */
                public Builder seed(long value) {
                    values.put("seed", value);
                    return this;
                }

                /** Negative prompt / random seed / auto-enhance prompt (optional) */
                public Builder enhancePrompt(boolean value) {
                    values.put("enhancePrompt", value);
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
                    RequestParams.require(values, "vidu-image/image-to-image", "model", "imageUrls");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * Vidu Image — Text to Image.
     *
     * <p><code>POST /api/octoway/generator/vidu</code>
     */
    public static final class ViduImageTextToImage extends TaskCapability<ViduImageTextToImage.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("vidu-image/text-to-image", "POST", "/api/octoway/generator/vidu").queryPath("/api/octoway/info/vidu?id={id}");

        ViduImageTextToImage(HttpCore http) {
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

                /** Sub-model: vidu-image-q2 Required. */
                public Builder model(String value) {
                    if (value != null) {
                        values.put("model", value);
                    }
                    return this;
                }

                /** Image description Required. */
                public Builder prompt(String value) {
                    if (value != null) {
                        values.put("prompt", value);
                    }
                    return this;
                }

                /** 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by vidu-image-q2 (others use the default output and reject it) */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Aspect ratio, e.g. 1:1 / 16:9 / 9:16 */
                public Builder aspectRatio(String value) {
                    if (value != null) {
                        values.put("aspectRatio", value);
                    }
                    return this;
                }

                /** Negative prompt / random seed / auto-enhance prompt (optional) */
                public Builder negativePrompt(String value) {
                    if (value != null) {
                        values.put("negativePrompt", value);
                    }
                    return this;
                }

                /** Negative prompt / random seed / auto-enhance prompt (optional) */
                public Builder seed(long value) {
                    values.put("seed", value);
                    return this;
                }

                /** Negative prompt / random seed / auto-enhance prompt (optional) */
                public Builder enhancePrompt(boolean value) {
                    values.put("enhancePrompt", value);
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
                    RequestParams.require(values, "vidu-image/text-to-image", "model", "prompt");
                    return new Request(values);
                }
            }
        }
    }

    public static final class ViduImageNs {
        private final ViduImageImageToImage imageToImage;
        private final ViduImageTextToImage textToImage;

        ViduImageNs(HttpCore http) {
            this.imageToImage = new ViduImageImageToImage(http);
            this.textToImage = new ViduImageTextToImage(http);
        }

        public ViduImageImageToImage imageToImage() {
            return imageToImage;
        }

        public ViduImageTextToImage textToImage() {
            return textToImage;
        }
    }
}
