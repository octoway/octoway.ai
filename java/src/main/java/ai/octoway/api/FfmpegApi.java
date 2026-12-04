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

/** <code>client.ffmpeg()</code>: generated from the spec. */
@SuppressWarnings({"unused", "rawtypes"})
public final class FfmpegApi {
    private final BurnSubtitle burnSubtitle;
    private final Compress compress;
    private final Concat concat;
    private final ConcatTransition concatTransition;
    private final ExtractAudio extractAudio;
    private final ExtractFrame extractFrame;
    private final Frames frames;
    private final Mux mux;
    private final MuxTimeline muxTimeline;
    private final OverlayText overlayText;
    private final Probe probe;
    private final Qc qc;
    private final Scale scale;
    private final Thumbnail thumbnail;
    private final ToGif toGif;
    private final Transcode transcode;
    private final Trim trim;
    private final Upload upload;
    private final Watermark watermark;

    /** Created by the client; not meant to be called directly. */
    public FfmpegApi(HttpCore http) {
        this.burnSubtitle = new BurnSubtitle(http);
        this.compress = new Compress(http);
        this.concat = new Concat(http);
        this.concatTransition = new ConcatTransition(http);
        this.extractAudio = new ExtractAudio(http);
        this.extractFrame = new ExtractFrame(http);
        this.frames = new Frames(http);
        this.mux = new Mux(http);
        this.muxTimeline = new MuxTimeline(http);
        this.overlayText = new OverlayText(http);
        this.probe = new Probe(http);
        this.qc = new Qc(http);
        this.scale = new Scale(http);
        this.thumbnail = new Thumbnail(http);
        this.toGif = new ToGif(http);
        this.transcode = new Transcode(http);
        this.trim = new Trim(http);
        this.upload = new Upload(http);
        this.watermark = new Watermark(http);
    }

    public BurnSubtitle burnSubtitle() {
        return burnSubtitle;
    }

    public Compress compress() {
        return compress;
    }

    public Concat concat() {
        return concat;
    }

    public ConcatTransition concatTransition() {
        return concatTransition;
    }

    public ExtractAudio extractAudio() {
        return extractAudio;
    }

    public ExtractFrame extractFrame() {
        return extractFrame;
    }

    public Frames frames() {
        return frames;
    }

    public Mux mux() {
        return mux;
    }

    public MuxTimeline muxTimeline() {
        return muxTimeline;
    }

    public OverlayText overlayText() {
        return overlayText;
    }

    public Probe probe() {
        return probe;
    }

    public Qc qc() {
        return qc;
    }

    public Scale scale() {
        return scale;
    }

    public Thumbnail thumbnail() {
        return thumbnail;
    }

    public ToGif toGif() {
        return toGif;
    }

    public Transcode transcode() {
        return transcode;
    }

    public Trim trim() {
        return trim;
    }

    public Upload upload() {
        return upload;
    }

    public Watermark watermark() {
        return watermark;
    }

    /**
     * FFmpeg — Burn Subtitle.
     *
     * <p><code>POST /v1/ffmpeg/burn_subtitle</code>
     */
    public static final class BurnSubtitle extends TaskCapability<BurnSubtitle.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("ffmpeg/burn_subtitle", "POST", "/v1/ffmpeg/burn_subtitle").queryPath("/v1/ffmpeg/info?id={id}");

        BurnSubtitle(HttpCore http) {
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

                /** Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN Required. */
                public Builder inputUrl(String value) {
                    if (value != null) {
                        values.put("inputUrl", value);
                    }
                    return this;
                }

                /** Subtitle file URL (trusted allowlist domain); recognizes .srt / .ass / .vtt, other extensions treated as .srt Required. */
                public Builder subtitleUrl(String value) {
                    if (value != null) {
                        values.put("subtitleUrl", value);
                    }
                    return this;
                }

                /** Mode: soft (mov_text switchable track, no re-encode, mp4 output) / hard (burned into pixels, video re-encoded, audio copied), default soft */
                public Builder mode(String value) {
                    if (value != null) {
                        values.put("mode", value);
                    }
                    return this;
                }

                /** Completion webhook URL (optional) */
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
                    RequestParams.require(values, "ffmpeg/burn_subtitle", "inputUrl", "subtitleUrl");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * FFmpeg — Compress.
     *
     * <p><code>POST /v1/ffmpeg/compress</code>
     */
    public static final class Compress extends TaskCapability<Compress.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("ffmpeg/compress", "POST", "/v1/ffmpeg/compress").queryPath("/v1/ffmpeg/info?id={id}");

        Compress(HttpCore http) {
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

                /** Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN Required. */
                public Builder inputUrl(String value) {
                    if (value != null) {
                        values.put("inputUrl", value);
                    }
                    return this;
                }

                /** Quality [18,32], higher = smaller, default 26 */
                public Builder crf(long value) {
                    values.put("crf", value);
                    return this;
                }

                /** Target bitrate [100k,8000k]; alternative to crf */
                public Builder targetBitrate(String value) {
                    if (value != null) {
                        values.put("targetBitrate", value);
                    }
                    return this;
                }

                /** Completion webhook URL (optional) */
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
                    RequestParams.require(values, "ffmpeg/compress", "inputUrl");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * FFmpeg — Concat.
     *
     * <p><code>POST /v1/ffmpeg/concat</code>
     */
    public static final class Concat extends TaskCapability<Concat.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("ffmpeg/concat", "POST", "/v1/ffmpeg/concat").queryPath("/v1/ffmpeg/info?id={id}");

        Concat(HttpCore http) {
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

                /** Video URL array, 2-200; order is the concat order; mismatched codec/resolution is auto re-encoded to align Required. */
                public Builder inputUrls(List<?> value) {
                    if (value != null) {
                        values.put("inputUrls", value);
                    }
                    return this;
                }

                /** Completion webhook URL (optional) */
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
                    RequestParams.require(values, "ffmpeg/concat", "inputUrls");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * FFmpeg — Concat with Transitions.
     *
     * <p><code>POST /v1/ffmpeg/concat_transition</code>
     */
    public static final class ConcatTransition extends TaskCapability<ConcatTransition.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("ffmpeg/concat_transition", "POST", "/v1/ffmpeg/concat_transition").queryPath("/v1/ffmpeg/info?id={id}");

        ConcatTransition(HttpCore http) {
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

                /** Video URL array, 2-500, in play order Required. */
                public Builder inputUrls(List<?> value) {
                    if (value != null) {
                        values.put("inputUrls", value);
                    }
                    return this;
                }

                /** Per-seam transitions, length exactly inputUrls − 1; each { index: 0..N-2 ascending, kind: none / crossfade / dip, durationMs: ms (0 for none) }. crossfade shortens total length via overlap; dip is dip-to-black and keeps total length Required. */
                public Builder transitions(List<?> value) {
                    if (value != null) {
                        values.put("transitions", value);
                    }
                    return this;
                }

                /** Head fade-in from black (ms), default 0; does not change total length */
                public Builder headFadeInMs(long value) {
                    values.put("headFadeInMs", value);
                    return this;
                }

                /** Tail fade-out to black (ms), default 0; does not change total length */
                public Builder tailFadeOutMs(long value) {
                    values.put("tailFadeOutMs", value);
                    return this;
                }

                /** Completion webhook URL (optional) */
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
                    RequestParams.require(values, "ffmpeg/concat_transition", "inputUrls", "transitions");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * FFmpeg — Extract Audio.
     *
     * <p><code>POST /v1/ffmpeg/extract_audio</code>
     */
    public static final class ExtractAudio extends TaskCapability<ExtractAudio.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("ffmpeg/extract_audio", "POST", "/v1/ffmpeg/extract_audio").queryPath("/v1/ffmpeg/info?id={id}");

        ExtractAudio(HttpCore http) {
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

                /** Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN Required. */
                public Builder inputUrl(String value) {
                    if (value != null) {
                        values.put("inputUrl", value);
                    }
                    return this;
                }

                /** Audio format: mp3 / aac / wav, default mp3 */
                public Builder format(String value) {
                    if (value != null) {
                        values.put("format", value);
                    }
                    return this;
                }

                /** Completion webhook URL (optional) */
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
                    RequestParams.require(values, "ffmpeg/extract_audio", "inputUrl");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * FFmpeg — Extract Single Frame.
     *
     * <p><code>POST /v1/ffmpeg/extract_frame</code>
     */
    public static final class ExtractFrame extends TaskCapability<ExtractFrame.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("ffmpeg/extract_frame", "POST", "/v1/ffmpeg/extract_frame").queryPath("/v1/ffmpeg/info?id={id}");

        ExtractFrame(HttpCore http) {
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

                /** Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN Required. */
                public Builder inputUrl(String value) {
                    if (value != null) {
                        values.put("inputUrl", value);
                    }
                    return this;
                }

                /** "last" for the last frame (default), or a number of seconds for that moment; a value past the duration falls back to the last frame */
                public Builder position(Object value) {
                    if (value != null) {
                        values.put("position", value);
                    }
                    return this;
                }

                /** Image format: png (default) / jpg */
                public Builder format(String value) {
                    if (value != null) {
                        values.put("format", value);
                    }
                    return this;
                }

                /** Completion webhook URL (optional) */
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
                    RequestParams.require(values, "ffmpeg/extract_frame", "inputUrl");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * FFmpeg — Extract Frames.
     *
     * <p><code>POST /v1/ffmpeg/frames</code>
     */
    public static final class Frames extends TaskCapability<Frames.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("ffmpeg/frames", "POST", "/v1/ffmpeg/frames").queryPath("/v1/ffmpeg/info?id={id}");

        Frames(HttpCore http) {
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

                /** Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN Required. */
                public Builder inputUrl(String value) {
                    if (value != null) {
                        values.put("inputUrl", value);
                    }
                    return this;
                }

                /** Interval (sec) [0.5,60], default 1; or use fps */
                public Builder interval(double value) {
                    values.put("interval", value);
                    return this;
                }

                /** Frames per sec [0.1,5]; or use interval */
                public Builder fps(double value) {
                    values.put("fps", value);
                    return this;
                }

                /** Image format: jpg / png, default jpg */
                public Builder format(String value) {
                    if (value != null) {
                        values.put("format", value);
                    }
                    return this;
                }

                /** Completion webhook URL (optional) */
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
                    RequestParams.require(values, "ffmpeg/frames", "inputUrl");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * FFmpeg — Mux Audio.
     *
     * <p><code>POST /v1/ffmpeg/mux</code>
     */
    public static final class Mux extends TaskCapability<Mux.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("ffmpeg/mux", "POST", "/v1/ffmpeg/mux").queryPath("/v1/ffmpeg/info?id={id}");

        Mux(HttpCore http) {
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

                /** Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN Required. */
                public Builder inputUrl(String value) {
                    if (value != null) {
                        values.put("inputUrl", value);
                    }
                    return this;
                }

                /** Audio URL (allowlist domain) Required. */
                public Builder audioUrl(String value) {
                    if (value != null) {
                        values.put("audioUrl", value);
                    }
                    return this;
                }

                /** replace / add audio track, default replace */
                public Builder mode(String value) {
                    if (value != null) {
                        values.put("mode", value);
                    }
                    return this;
                }

                /** Completion webhook URL (optional) */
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
                    RequestParams.require(values, "ffmpeg/mux", "inputUrl", "audioUrl");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * FFmpeg — Timeline Audio Mux.
     *
     * <p><code>POST /v1/ffmpeg/mux_timeline</code>
     */
    public static final class MuxTimeline extends TaskCapability<MuxTimeline.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("ffmpeg/mux_timeline", "POST", "/v1/ffmpeg/mux_timeline").queryPath("/v1/ffmpeg/info?id={id}");

        MuxTimeline(HttpCore http) {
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

                /** Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN Required. */
                public Builder inputUrl(String value) {
                    if (value != null) {
                        values.put("inputUrl", value);
                    }
                    return this;
                }

                /** Audio URL array, 1-100, all on allowlist domains Required. */
                public Builder audioUrls(List<?> value) {
                    if (value != null) {
                        values.put("audioUrls", value);
                    }
                    return this;
                }

                /** Start offset (sec) per audio; length must equal audioUrls, non-negative and non-decreasing Required. */
                public Builder offsets(List<?> value) {
                    if (value != null) {
                        values.put("offsets", value);
                    }
                    return this;
                }

                /** replace drops the original track (default) / add mixes with it (auto-falls back to replace when the video has no audio track) */
                public Builder mode(String value) {
                    if (value != null) {
                        values.put("mode", value);
                    }
                    return this;
                }

                /** Whether output equals the video length: true (default) pads silence if short, trims if long; false leaves it unconstrained */
                public Builder keepVideoLength(boolean value) {
                    values.put("keepVideoLength", value);
                    return this;
                }

                /** Completion webhook URL (optional) */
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
                    RequestParams.require(values, "ffmpeg/mux_timeline", "inputUrl", "audioUrls", "offsets");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * FFmpeg — Character Nameplate.
     *
     * <p><code>POST /v1/ffmpeg/overlay_text</code>
     */
    public static final class OverlayText extends TaskCapability<OverlayText.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("ffmpeg/overlay_text", "POST", "/v1/ffmpeg/overlay_text").queryPath("/v1/ffmpeg/info?id={id}");

        OverlayText(HttpCore http) {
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

                /** Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN Required. */
                public Builder inputUrl(String value) {
                    if (value != null) {
                        values.put("inputUrl", value);
                    }
                    return this;
                }

                /** Nameplate array, 1-4 items; each { style: style name (currently only nameplate), startMs: appearance time in ms (&gt;=0), durationMs: display length in ms (&gt;0), slot: vertical slot 0-3 (default 0, no duplicates within one request), title: character name (required, single line &lt;=64 chars), subtitle: role subtitle (optional, single line &lt;=64 chars), align: horizontal alignment (optional, left / right / center, default left; title and subtitle align together, right uses the same margin as left) }. A window past the video end is clamped to the tail; an item starting after the end is silently dropped Required. */
                public Builder overlays(List<?> value) {
                    if (value != null) {
                        values.put("overlays", value);
                    }
                    return this;
                }

                /** Completion webhook URL (optional) */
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
                    RequestParams.require(values, "ffmpeg/overlay_text", "inputUrl", "overlays");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * FFmpeg — Media Probe.
     *
     * <p><code>POST /v1/ffmpeg/probe</code>
     */
    public static final class Probe extends TaskCapability<Probe.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("ffmpeg/probe", "POST", "/v1/ffmpeg/probe").queryPath("/v1/ffmpeg/info?id={id}");

        Probe(HttpCore http) {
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

                /** Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN Required. */
                public Builder inputUrl(String value) {
                    if (value != null) {
                        values.put("inputUrl", value);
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
                    RequestParams.require(values, "ffmpeg/probe", "inputUrl");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * FFmpeg — Deep QC.
     *
     * <p><code>POST /v1/ffmpeg/qc</code>
     */
    public static final class Qc extends TaskCapability<Qc.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("ffmpeg/qc", "POST", "/v1/ffmpeg/qc").queryPath("/v1/ffmpeg/info?id={id}");

        Qc(HttpCore http) {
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

                /** Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN Required. */
                public Builder inputUrl(String value) {
                    if (value != null) {
                        values.put("inputUrl", value);
                    }
                    return this;
                }

                /** Completion webhook URL (optional) */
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
                    RequestParams.require(values, "ffmpeg/qc", "inputUrl");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * FFmpeg — Scale.
     *
     * <p><code>POST /v1/ffmpeg/scale</code>
     */
    public static final class Scale extends TaskCapability<Scale.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("ffmpeg/scale", "POST", "/v1/ffmpeg/scale").queryPath("/v1/ffmpeg/info?id={id}");

        Scale(HttpCore http) {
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

                /** Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN Required. */
                public Builder inputUrl(String value) {
                    if (value != null) {
                        values.put("inputUrl", value);
                    }
                    return this;
                }

                /** Target: 480p / 720p / 1080p Required. */
                public Builder resolution(String value) {
                    if (value != null) {
                        values.put("resolution", value);
                    }
                    return this;
                }

                /** Completion webhook URL (optional) */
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
                    RequestParams.require(values, "ffmpeg/scale", "inputUrl", "resolution");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * FFmpeg — Thumbnail.
     *
     * <p><code>POST /v1/ffmpeg/thumbnail</code>
     */
    public static final class Thumbnail extends TaskCapability<Thumbnail.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("ffmpeg/thumbnail", "POST", "/v1/ffmpeg/thumbnail").queryPath("/v1/ffmpeg/info?id={id}");

        Thumbnail(HttpCore http) {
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

                /** Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN Required. */
                public Builder inputUrl(String value) {
                    if (value != null) {
                        values.put("inputUrl", value);
                    }
                    return this;
                }

                /** Capture time (sec, &gt;=0), default 0 */
                public Builder time(double value) {
                    values.put("time", value);
                    return this;
                }

                /** Image format: jpg / png, default jpg */
                public Builder format(String value) {
                    if (value != null) {
                        values.put("format", value);
                    }
                    return this;
                }

                /** Completion webhook URL (optional) */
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
                    RequestParams.require(values, "ffmpeg/thumbnail", "inputUrl");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * FFmpeg — Video to GIF.
     *
     * <p><code>POST /v1/ffmpeg/to_gif</code>
     */
    public static final class ToGif extends TaskCapability<ToGif.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("ffmpeg/to_gif", "POST", "/v1/ffmpeg/to_gif").queryPath("/v1/ffmpeg/info?id={id}");

        ToGif(HttpCore http) {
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

                /** Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN Required. */
                public Builder inputUrl(String value) {
                    if (value != null) {
                        values.put("inputUrl", value);
                    }
                    return this;
                }

                /** FPS [5,25], default 12 */
                public Builder fps(long value) {
                    values.put("fps", value);
                    return this;
                }

                /** Width px [160,720], aspect-kept, default 480 */
                public Builder width(long value) {
                    values.put("width", value);
                    return this;
                }

                /** Start sec, default 0 */
                public Builder start(double value) {
                    values.put("start", value);
                    return this;
                }

                /** Clip length (sec), default full length */
                public Builder duration(double value) {
                    values.put("duration", value);
                    return this;
                }

                /** Completion webhook URL (optional) */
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
                    RequestParams.require(values, "ffmpeg/to_gif", "inputUrl");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * FFmpeg — Transcode.
     *
     * <p><code>POST /v1/ffmpeg/transcode</code>
     */
    public static final class Transcode extends TaskCapability<Transcode.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("ffmpeg/transcode", "POST", "/v1/ffmpeg/transcode").queryPath("/v1/ffmpeg/info?id={id}");

        Transcode(HttpCore http) {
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

                /** Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN Required. */
                public Builder inputUrl(String value) {
                    if (value != null) {
                        values.put("inputUrl", value);
                    }
                    return this;
                }

                /** Container: mp4 / webm / mkv, default mp4 */
                public Builder format(String value) {
                    if (value != null) {
                        values.put("format", value);
                    }
                    return this;
                }

                /** Video codec: h264 / h265 / vp9, default h264 */
                public Builder vcodec(String value) {
                    if (value != null) {
                        values.put("vcodec", value);
                    }
                    return this;
                }

                /** Audio codec: aac / opus / copy, default aac */
                public Builder acodec(String value) {
                    if (value != null) {
                        values.put("acodec", value);
                    }
                    return this;
                }

                /** Completion webhook URL (optional) */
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
                    RequestParams.require(values, "ffmpeg/transcode", "inputUrl");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * FFmpeg — Trim.
     *
     * <p><code>POST /v1/ffmpeg/trim</code>
     */
    public static final class Trim extends TaskCapability<Trim.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("ffmpeg/trim", "POST", "/v1/ffmpeg/trim").queryPath("/v1/ffmpeg/info?id={id}");

        Trim(HttpCore http) {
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

                /** Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN Required. */
                public Builder inputUrl(String value) {
                    if (value != null) {
                        values.put("inputUrl", value);
                    }
                    return this;
                }

                /** Start time (sec, &gt;=0) Required. */
                public Builder start(double value) {
                    values.put("start", value);
                    return this;
                }

                /** End time (sec, &gt;start) Required. */
                public Builder end(double value) {
                    values.put("end", value);
                    return this;
                }

                /** Completion webhook URL (optional) */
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
                    RequestParams.require(values, "ffmpeg/trim", "inputUrl", "start", "end");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * FFmpeg — Upload File.
     *
     * <p><code>POST /v1/ffmpeg/upload</code>
     */
    public static final class Upload extends TaskCapability<Upload.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("ffmpeg/upload", "POST", "/v1/ffmpeg/upload").queryPath("/v1/ffmpeg/info?id={id}").multipart();

        Upload(HttpCore http) {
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

                /** Media file, &lt;=200MB (multipart form field) Required. */
                public Builder file(Upload value) {
                    if (value != null) {
                        values.put("file", value);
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
                    RequestParams.require(values, "ffmpeg/upload", "file");
                    return new Request(values);
                }
            }
        }
    }

    /**
     * FFmpeg — Watermark.
     *
     * <p><code>POST /v1/ffmpeg/watermark</code>
     */
    public static final class Watermark extends TaskCapability<Watermark.Request> {
        private static final Descriptor DESCRIPTOR = Descriptor.of("ffmpeg/watermark", "POST", "/v1/ffmpeg/watermark").queryPath("/v1/ffmpeg/info?id={id}");

        Watermark(HttpCore http) {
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

                /** Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN Required. */
                public Builder inputUrl(String value) {
                    if (value != null) {
                        values.put("inputUrl", value);
                    }
                    return this;
                }

                /** Watermark image URL (allowlist domain) Required. */
                public Builder imageUrl(String value) {
                    if (value != null) {
                        values.put("imageUrl", value);
                    }
                    return this;
                }

                /** Position: tl / tr / bl / br / center, default br */
                public Builder position(String value) {
                    if (value != null) {
                        values.put("position", value);
                    }
                    return this;
                }

                /** Opacity [0,1], default 1.0 */
                public Builder opacity(double value) {
                    values.put("opacity", value);
                    return this;
                }

                /** Margin px [0,200], default 10 */
                public Builder margin(long value) {
                    values.put("margin", value);
                    return this;
                }

                /** Completion webhook URL (optional) */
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
                    RequestParams.require(values, "ffmpeg/watermark", "inputUrl", "imageUrl");
                    return new Request(values);
                }
            }
        }
    }
}
