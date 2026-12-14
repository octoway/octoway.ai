// GENERATED FILE — do not edit by hand. Regenerate with `node scripts/gen/index.mjs` after updating spec/openapi.json.
// Source: spec/openapi.json — 129 capabilities.
/* eslint-disable */
import { AsyncCapability, SyncCapability, type Descriptor, type Uploadable } from '../core/capability.js';
import type { HttpClient } from '../core/http.js';

/** ElevenLabs SFX — Generate Sound Effect */
export interface ElevenlabsSoundEffectRequest {
  /** Sub-model: elevenlabs-sound-v2 */
  model: string;
  /** Sound effect description */
  prompt: string;
  /** Duration (sec) 1-30, default 5 */
  duration?: number;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** FFmpeg — Burn Subtitle */
export interface FfmpegBurnSubtitleRequest {
  /** Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN */
  inputUrl: string;
  /** Subtitle file URL (trusted allowlist domain); recognizes .srt / .ass / .vtt, other extensions treated as .srt */
  subtitleUrl: string;
  /** Mode: soft (mov_text switchable track, no re-encode, mp4 output) / hard (burned into pixels, video re-encoded, audio copied), default soft */
  mode?: string;
  /** Completion webhook URL (optional) */
  webhookUrl?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** FFmpeg — Compress */
export interface FfmpegCompressRequest {
  /** Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN */
  inputUrl: string;
  /** Quality [18,32], higher = smaller, default 26 */
  crf?: number;
  /** Target bitrate [100k,8000k]; alternative to crf */
  targetBitrate?: string;
  /** Completion webhook URL (optional) */
  webhookUrl?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** FFmpeg — Concat */
export interface FfmpegConcatRequest {
  /** Video URL array, 2-200; order is the concat order; mismatched codec/resolution is auto re-encoded to align */
  inputUrls: Array<string>;
  /** Completion webhook URL (optional) */
  webhookUrl?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** FFmpeg — Concat with Transitions */
export interface FfmpegConcatTransitionRequest {
  /** Video URL array, 2-500, in play order */
  inputUrls: Array<string>;
  /** Per-seam transitions, length exactly inputUrls − 1; each { index: 0..N-2 ascending, kind: none / crossfade / dip, durationMs: ms (0 for none) }. crossfade shortens total length via overlap; dip is dip-to-black and keeps total length */
  transitions: Array<Record<string, unknown>>;
  /** Head fade-in from black (ms), default 0; does not change total length */
  headFadeInMs?: number;
  /** Tail fade-out to black (ms), default 0; does not change total length */
  tailFadeOutMs?: number;
  /** Completion webhook URL (optional) */
  webhookUrl?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** FFmpeg — Extract Audio */
export interface FfmpegExtractAudioRequest {
  /** Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN */
  inputUrl: string;
  /** Audio format: mp3 / aac / wav, default mp3 */
  format?: string;
  /** Completion webhook URL (optional) */
  webhookUrl?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** FFmpeg — Extract Single Frame */
export interface FfmpegExtractFrameRequest {
  /** Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN */
  inputUrl: string;
  /** "last" for the last frame (default), or a number of seconds for that moment; a value past the duration falls back to the last frame */
  position?: string | number;
  /** Image format: png (default) / jpg */
  format?: string;
  /** Completion webhook URL (optional) */
  webhookUrl?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** FFmpeg — Extract Frames */
export interface FfmpegFramesRequest {
  /** Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN */
  inputUrl: string;
  /** Interval (sec) [0.5,60], default 1; or use fps */
  interval?: number;
  /** Frames per sec [0.1,5]; or use interval */
  fps?: number;
  /** Image format: jpg / png, default jpg */
  format?: string;
  /** Completion webhook URL (optional) */
  webhookUrl?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** FFmpeg — Mux Audio */
export interface FfmpegMuxRequest {
  /** Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN */
  inputUrl: string;
  /** Audio URL (allowlist domain) */
  audioUrl: string;
  /** replace / add audio track, default replace */
  mode?: string;
  /** Completion webhook URL (optional) */
  webhookUrl?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** FFmpeg — Timeline Audio Mux */
export interface FfmpegMuxTimelineRequest {
  /** Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN */
  inputUrl: string;
  /** Audio URL array, 1-100, all on allowlist domains */
  audioUrls: Array<string>;
  /** Start offset (sec) per audio; length must equal audioUrls, non-negative and non-decreasing */
  offsets: Array<number>;
  /** replace drops the original track (default) / add mixes with it (auto-falls back to replace when the video has no audio track) */
  mode?: string;
  /** Whether output equals the video length: true (default) pads silence if short, trims if long; false leaves it unconstrained */
  keepVideoLength?: boolean;
  /** Completion webhook URL (optional) */
  webhookUrl?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** FFmpeg — Character Nameplate */
export interface FfmpegOverlayTextRequest {
  /** Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN */
  inputUrl: string;
  /** Nameplate array, 1-4 items; each { style: style name (currently only nameplate), startMs: appearance time in ms (>=0), durationMs: display length in ms (>0), slot: vertical slot 0-3 (default 0, no duplicates within one request), title: character name (required, single line <=64 chars), subtitle: role subtitle (optional, single line <=64 chars), align: horizontal alignment (optional, left / right / center, default left; title and subtitle align together, right uses the same margin as left) }. A window past the video end is clamped to the tail; an item starting after the end is silently dropped */
  overlays: Array<Record<string, unknown>>;
  /** Completion webhook URL (optional) */
  webhookUrl?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** FFmpeg — Media Probe */
export interface FfmpegProbeRequest {
  /** Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN */
  inputUrl: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** FFmpeg — Deep QC */
export interface FfmpegQcRequest {
  /** Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN */
  inputUrl: string;
  /** Completion webhook URL (optional) */
  webhookUrl?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** FFmpeg — Scale */
export interface FfmpegScaleRequest {
  /** Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN */
  inputUrl: string;
  /** Target: 480p / 720p / 1080p */
  resolution: string;
  /** Completion webhook URL (optional) */
  webhookUrl?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** FFmpeg — Thumbnail */
export interface FfmpegThumbnailRequest {
  /** Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN */
  inputUrl: string;
  /** Capture time (sec, >=0), default 0 */
  time?: number;
  /** Image format: jpg / png, default jpg */
  format?: string;
  /** Completion webhook URL (optional) */
  webhookUrl?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** FFmpeg — Video to GIF */
export interface FfmpegToGifRequest {
  /** Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN */
  inputUrl: string;
  /** FPS [5,25], default 12 */
  fps?: number;
  /** Width px [160,720], aspect-kept, default 480 */
  width?: number;
  /** Start sec, default 0 */
  start?: number;
  /** Clip length (sec), default full length */
  duration?: number;
  /** Completion webhook URL (optional) */
  webhookUrl?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** FFmpeg — Transcode */
export interface FfmpegTranscodeRequest {
  /** Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN */
  inputUrl: string;
  /** Container: mp4 / webm / mkv, default mp4 */
  format?: string;
  /** Video codec: h264 / h265 / vp9, default h264 */
  vcodec?: string;
  /** Audio codec: aac / opus / copy, default aac */
  acodec?: string;
  /** Completion webhook URL (optional) */
  webhookUrl?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** FFmpeg — Trim */
export interface FfmpegTrimRequest {
  /** Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN */
  inputUrl: string;
  /** Start time (sec, >=0) */
  start: number;
  /** End time (sec, >start) */
  end: number;
  /** Completion webhook URL (optional) */
  webhookUrl?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** FFmpeg — Upload File */
export interface FfmpegUploadRequest {
  /** Media file, <=200MB (multipart form field) */
  file: Uploadable;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** FFmpeg — Watermark */
export interface FfmpegWatermarkRequest {
  /** Input media URL on a trusted allowlist domain (platform CDN or a trusted-source CDN); upload first to obtain one, or use an asset URL already on a trusted CDN */
  inputUrl: string;
  /** Watermark image URL (allowlist domain) */
  imageUrl: string;
  /** Position: tl / tr / bl / br / center, default br */
  position?: string;
  /** Opacity [0,1], default 1.0 */
  opacity?: number;
  /** Margin px [0,200], default 10 */
  margin?: number;
  /** Completion webhook URL (optional) */
  webhookUrl?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Grok Video — grok-imagine-video */
export interface GrokGrokImagineVideoRequest {
  /** Fixed: grok-imagine-video */
  model: string;
  /** Video description */
  prompt?: string;
  /** Image-to-video reference image(s), multiple supported (optional). */
  imageUrls?: Array<string>;
  /** Duration (sec), custom >=1, default 6; directly affects billing. */
  duration?: number;
  /** 480p / 720p only (invalid falls back to 480p), default 480p. */
  resolution?: string;
  /** Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9 */
  aspectRatio?: string;
  /** fun / normal / spicy (invalid ignored) */
  mode?: string;
  /** Enable NSFW check, default false */
  nsfwChecker?: boolean;
  /** Completion callback URL */
  callBackUrl?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Grok Video — grok-imagine-video-1.5-preview */
export interface GrokGrokImagineVideo15PreviewRequest {
  /** Fixed: grok-imagine-video-1.5-preview */
  model: string;
  /** Video description */
  prompt?: string;
  /** Image-to-video reference image, single only (optional). */
  imageUrls?: Array<string>;
  /** Duration (sec), custom >=1, default 6; directly affects billing. */
  duration?: number;
  /** 480p / 720p only (invalid falls back to 480p), default 480p. */
  resolution?: string;
  /** Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9 */
  aspectRatio?: string;
  /** fun / normal / spicy (invalid ignored) */
  mode?: string;
  /** Enable NSFW check, default false */
  nsfwChecker?: boolean;
  /** Completion callback URL */
  callBackUrl?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Grok Video — grok-video-1.5-max */
export interface GrokGrokVideo15MaxRequest {
  /** Fixed: grok-video-1.5-max */
  model: string;
  /** Video description */
  prompt?: string;
  /** First-frame reference image for image-to-video (optional). */
  imageUrls?: Array<string>;
  /** Duration (sec), custom >=1, default 6; directly affects billing. */
  duration?: number;
  /** 480p / 540p / 720p / 1080p, default 480p. */
  resolution?: string;
  /** Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9 */
  aspectRatio?: string;
  /** fun / normal / spicy (invalid ignored) */
  mode?: string;
  /** Enable NSFW check, default false */
  nsfwChecker?: boolean;
  /** Completion callback URL */
  callBackUrl?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Grok Video — grok-video-1.5-pro */
export interface GrokGrokVideo15ProRequest {
  /** Fixed: grok-video-1.5-pro */
  model: string;
  /** Video description */
  prompt?: string;
  /** First-frame reference image for image-to-video (optional). */
  imageUrls?: Array<string>;
  /** Duration (sec), custom >=1, default 6; directly affects billing. */
  duration?: number;
  /** 480p / 540p / 720p / 1080p, default 480p. */
  resolution?: string;
  /** Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9 */
  aspectRatio?: string;
  /** fun / normal / spicy (invalid ignored) */
  mode?: string;
  /** Enable NSFW check, default false */
  nsfwChecker?: boolean;
  /** Completion callback URL */
  callBackUrl?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Grok Video — grok-video-3-max */
export interface GrokGrokVideo3MaxRequest {
  /** Fixed: grok-video-3-max */
  model: string;
  /** Video description */
  prompt?: string;
  /** Optional first-frame reference image. */
  imageUrls?: Array<string>;
  /** Fixed 15s (input ignored). */
  duration?: number;
  /** 480p / 540p / 720p / 1080p, default 480p. */
  resolution?: string;
  /** Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9 */
  aspectRatio?: string;
  /** fun / normal / spicy (invalid ignored) */
  mode?: string;
  /** Enable NSFW check, default false */
  nsfwChecker?: boolean;
  /** Completion callback URL */
  callBackUrl?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Grok Video — grok-video-3-pro */
export interface GrokGrokVideo3ProRequest {
  /** Fixed: grok-video-3-pro */
  model: string;
  /** Video description */
  prompt?: string;
  /** Optional first-frame reference image. */
  imageUrls?: Array<string>;
  /** Fixed 10s (input ignored). */
  duration?: number;
  /** 480p / 540p / 720p / 1080p, default 480p. */
  resolution?: string;
  /** Ratio 2:3 / 3:2 / 1:1 / 16:9 / 9:16, default 16:9 */
  aspectRatio?: string;
  /** fun / normal / spicy (invalid ignored) */
  mode?: string;
  /** Enable NSFW check, default false */
  nsfwChecker?: boolean;
  /** Completion callback URL */
  callBackUrl?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** HappyWan Video — Image / First-Last Frame Video */
export interface HappywanImageToVideoRequest {
  /** Sub-model: happywan-1.0 / happywan-1.0-prime (see the sub-model table below) */
  model: string;
  /** Video description (optional; materials can drive generation) */
  prompt?: string;
  /** First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls */
  firstFrameUrl: string;
  /** Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition) */
  lastFrameUrl?: string;
  /** Negative prompt (optional) */
  negativePrompt?: string;
  /** Duration (sec), range depends on the sub-model (see table), default 5 */
  duration?: number;
  /** 480P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled */
  resolution?: string;
  /** Whether to generate audio (optional; only happywan-1.0 / happywan-1.0-prime; omitted = the model's default behaviour; same price with or without audio) */
  generateAudio?: boolean;
  /** Whether to auto-enhance the prompt (optional) */
  enhancePrompt?: boolean;
  /** Random seed (optional) */
  seed?: number;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnFirstFrame?: boolean;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnLastFrame?: boolean;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnFrameAtSecond?: number;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** HappyWan Video — Reference to Video */
export interface HappywanReferenceToVideoRequest {
  /** Sub-model: happywan-1.0 / happywan-1.0-prime (see the sub-model table below) */
  model: string;
  /** Video description (optional; materials can drive generation) */
  prompt?: string;
  /** Reference image URL array (≤50, publicly reachable); send at least one of imageUrls / videoUrls */
  imageUrls?: Array<unknown>;
  /** Reference video URL (≤10; only happywan-1.0 / happywan-1.0-prime; billed at the "with reference video" tier) */
  videoUrls?: Array<unknown>;
  /** Reference audio URL array (≤10, publicly reachable); must be sent together with imageUrls / videoUrls, audio alone cannot drive a video */
  audioUrls?: Array<unknown>;
  /** Negative prompt (optional) */
  negativePrompt?: string;
  /** Duration (sec), range depends on the sub-model (see table), default 5 */
  duration?: number;
  /** 480P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled */
  resolution?: string;
  /** Aspect ratio: 21:9 / 16:9 / 9:16 / 3:2 / 2:3 / 3:4 / 4:3 / 1:1 / adaptive (adaptive = the model picks the frame) */
  aspectRatio?: string;
  /** Whether to generate audio (optional; only happywan-1.0 / happywan-1.0-prime; omitted = the model's default behaviour; same price with or without audio) */
  generateAudio?: boolean;
  /** Whether to auto-enhance the prompt (optional) */
  enhancePrompt?: boolean;
  /** Random seed (optional) */
  seed?: number;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnFirstFrame?: boolean;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnLastFrame?: boolean;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnFrameAtSecond?: number;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** HappyWan Video — Text to Video */
export interface HappywanTextToVideoRequest {
  /** Sub-model: happywan-1.0 / happywan-1.0-prime (see the sub-model table below) */
  model: string;
  /** Video description (required for text-to-video) */
  prompt: string;
  /** Negative prompt (optional) */
  negativePrompt?: string;
  /** Duration (sec), range depends on the sub-model (see table), default 5 */
  duration?: number;
  /** 480P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled */
  resolution?: string;
  /** Aspect ratio: 21:9 / 16:9 / 9:16 / 3:2 / 2:3 / 3:4 / 4:3 / 1:1 / adaptive (adaptive = the model picks the frame) */
  aspectRatio?: string;
  /** Whether to generate audio (optional; only happywan-1.0 / happywan-1.0-prime; omitted = the model's default behaviour; same price with or without audio) */
  generateAudio?: boolean;
  /** Whether to auto-enhance the prompt (optional) */
  enhancePrompt?: boolean;
  /** Random seed (optional) */
  seed?: number;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnFirstFrame?: boolean;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnLastFrame?: boolean;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnFrameAtSecond?: number;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Tencent Hunyuan Image · 3D — 3D Model Generation */
export interface HunyuanImage3dRequest {
  /** hunyuan-3d-3.1 / hunyuan-3d-3.1-geometry */
  model: string;
  /** Text description (or imageUrls) */
  prompt?: string;
  /** A single reference image (array with 1 item; or prompt) */
  imageUrls?: Array<unknown>;
  /** Random seed (optional) */
  seed?: number;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Tencent Hunyuan Image · 3D — Reference to Image */
export interface HunyuanImageImageToImageRequest {
  /** Sub-model: hunyuan-image-3.5-preview / hunyuan-image-3.0 */
  model: string;
  /** Image description (optional) */
  prompt?: string;
  /** Reference image URL array (publicly reachable); limit per the table */
  imageUrls: Array<unknown>;
  /** Aspect ratio, e.g. 1:1 / 16:9 / 9:16 */
  aspectRatio?: string;
  /** Negative prompt / random seed / auto-enhance prompt (optional) */
  negativePrompt?: string;
  /** Negative prompt / random seed / auto-enhance prompt (optional) */
  seed?: number;
  /** Negative prompt / random seed / auto-enhance prompt (optional) */
  enhancePrompt?: boolean;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Tencent Hunyuan Image · 3D — Panorama */
export interface HunyuanImagePanoramaRequest {
  /** Fixed hunyuan-world-panorama-2.1 */
  model: string;
  /** Scene description */
  prompt: string;
  /** Negative prompt / random seed / auto-enhance prompt (optional) */
  negativePrompt?: string;
  /** Negative prompt / random seed / auto-enhance prompt (optional) */
  seed?: number;
  /** Negative prompt / random seed / auto-enhance prompt (optional) */
  enhancePrompt?: boolean;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Tencent Hunyuan Image · 3D — Text to Image */
export interface HunyuanImageTextToImageRequest {
  /** Sub-model: hunyuan-image-3.5-preview / hunyuan-image-3.0 */
  model: string;
  /** Image description */
  prompt: string;
  /** Aspect ratio, e.g. 1:1 / 16:9 / 9:16 */
  aspectRatio?: string;
  /** Negative prompt / random seed / auto-enhance prompt (optional) */
  negativePrompt?: string;
  /** Negative prompt / random seed / auto-enhance prompt (optional) */
  seed?: number;
  /** Negative prompt / random seed / auto-enhance prompt (optional) */
  enhancePrompt?: boolean;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Tencent HunyuanVideo — Image / First-Last Frame Video */
export interface HunyuanImageToVideoRequest {
  /** Sub-model: hunyuan-video-1.5 (see the sub-model table below) */
  model: string;
  /** Video description (optional; materials can drive generation) */
  prompt?: string;
  /** First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls */
  firstFrameUrl: string;
  /** Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition) */
  lastFrameUrl?: string;
  /** Negative prompt (optional) */
  negativePrompt?: string;
  /** Duration (sec), range depends on the sub-model (see table), default 5 */
  duration?: number;
  /** 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled */
  resolution?: string;
  /** Whether to auto-enhance the prompt (optional) */
  enhancePrompt?: boolean;
  /** Random seed (optional) */
  seed?: number;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnFirstFrame?: boolean;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnLastFrame?: boolean;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnFrameAtSecond?: number;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Tencent HunyuanVideo — Text to Video */
export interface HunyuanTextToVideoRequest {
  /** Sub-model: hunyuan-video-1.5 (see the sub-model table below) */
  model: string;
  /** Video description (required for text-to-video) */
  prompt: string;
  /** Negative prompt (optional) */
  negativePrompt?: string;
  /** Duration (sec), range depends on the sub-model (see table), default 5 */
  duration?: number;
  /** 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled */
  resolution?: string;
  /** Aspect ratio, e.g. 16:9 / 9:16 / 1:1 */
  aspectRatio?: string;
  /** Whether to auto-enhance the prompt (optional) */
  enhancePrompt?: boolean;
  /** Random seed (optional) */
  seed?: number;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnFirstFrame?: boolean;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnLastFrame?: boolean;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnFrameAtSecond?: number;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Kling Image — Reference to Image */
export interface KlingImageImageToImageRequest {
  /** Sub-model: kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1 */
  model: string;
  /** Image description (optional) */
  prompt?: string;
  /** Reference image URL array (publicly reachable); limit per the table */
  imageUrls: Array<unknown>;
  /** 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1 (others use the default output and reject it) */
  resolution?: string;
  /** Aspect ratio, e.g. 1:1 / 16:9 / 9:16 */
  aspectRatio?: string;
  /** Number of images 1-9, billed per image, default 1 (only kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1) */
  numImages?: number;
  /** Negative prompt / random seed / auto-enhance prompt (optional) */
  negativePrompt?: string;
  /** Negative prompt / random seed / auto-enhance prompt (optional) */
  seed?: number;
  /** Negative prompt / random seed / auto-enhance prompt (optional) */
  enhancePrompt?: boolean;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Kling Image — Text to Image */
export interface KlingImageTextToImageRequest {
  /** Sub-model: kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1 */
  model: string;
  /** Image description */
  prompt: string;
  /** 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1 (others use the default output and reject it) */
  resolution?: string;
  /** Aspect ratio, e.g. 1:1 / 16:9 / 9:16 */
  aspectRatio?: string;
  /** Number of images 1-9, billed per image, default 1 (only kling-image-3.0 / kling-image-3.0-omni / kling-image-o1 / kling-image-2.1) */
  numImages?: number;
  /** Negative prompt / random seed / auto-enhance prompt (optional) */
  negativePrompt?: string;
  /** Negative prompt / random seed / auto-enhance prompt (optional) */
  seed?: number;
  /** Negative prompt / random seed / auto-enhance prompt (optional) */
  enhancePrompt?: boolean;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Kling — Image / First-Last Frame Video */
export interface KlingImageToVideoRequest {
  /** Sub-model: kling-3.0-turbo / kling-3.0-omni / kling-3.0 / kling-o1 / kling-2.6 / kling-2.5-turbo / kling-2.1 / kling-2.0 / kling-1.6 (see the sub-model table below) */
  model: string;
  /** Video description (optional; materials can drive generation) */
  prompt?: string;
  /** First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls */
  firstFrameUrl: string;
  /** Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition) */
  lastFrameUrl?: string;
  /** Negative prompt (optional) */
  negativePrompt?: string;
  /** Duration (sec), range depends on the sub-model (see table), default 5 */
  duration?: number;
  /** 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled */
  resolution?: string;
  /** Whether to generate audio, default false (only kling-3.0-omni / kling-3.0 / kling-2.6; billed at the audio tier) */
  generateAudio?: boolean;
  /** Whether to auto-enhance the prompt (optional) */
  enhancePrompt?: boolean;
  /** Random seed (optional) */
  seed?: number;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnFirstFrame?: boolean;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnLastFrame?: boolean;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnFrameAtSecond?: number;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Kling — Reference to Video */
export interface KlingReferenceToVideoRequest {
  /** Sub-model: kling-3.0-turbo / kling-3.0-omni / kling-3.0 / kling-o1 / kling-2.6 / kling-2.5-turbo / kling-2.1 / kling-2.0 / kling-1.6 (see the sub-model table below) */
  model: string;
  /** Video description (optional; materials can drive generation) */
  prompt?: string;
  /** Reference image URL array (≤7, publicly reachable); send at least one of imageUrls / videoUrls */
  imageUrls?: Array<unknown>;
  /** Reference video URL (≤1; only kling-3.0-omni / kling-o1; billed at the "with reference video" tier and cannot be combined with audio) */
  videoUrls?: Array<unknown>;
  /** Negative prompt (optional) */
  negativePrompt?: string;
  /** Duration (sec), range depends on the sub-model (see table), default 5 */
  duration?: number;
  /** 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled */
  resolution?: string;
  /** Aspect ratio, e.g. 16:9 / 9:16 / 1:1 */
  aspectRatio?: string;
  /** Whether to generate audio, default false (only kling-3.0-omni / kling-3.0 / kling-2.6; billed at the audio tier) */
  generateAudio?: boolean;
  /** Whether to auto-enhance the prompt (optional) */
  enhancePrompt?: boolean;
  /** Random seed (optional) */
  seed?: number;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnFirstFrame?: boolean;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnLastFrame?: boolean;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnFrameAtSecond?: number;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Kling — Text to Video */
export interface KlingTextToVideoRequest {
  /** Sub-model: kling-3.0-turbo / kling-3.0-omni / kling-3.0 / kling-o1 / kling-2.6 / kling-2.5-turbo / kling-2.1 / kling-2.0 / kling-1.6 (see the sub-model table below) */
  model: string;
  /** Video description (required for text-to-video) */
  prompt: string;
  /** Negative prompt (optional) */
  negativePrompt?: string;
  /** Duration (sec), range depends on the sub-model (see table), default 5 */
  duration?: number;
  /** 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled */
  resolution?: string;
  /** Aspect ratio, e.g. 16:9 / 9:16 / 1:1 */
  aspectRatio?: string;
  /** Whether to generate audio, default false (only kling-3.0-omni / kling-3.0 / kling-2.6; billed at the audio tier) */
  generateAudio?: boolean;
  /** Whether to auto-enhance the prompt (optional) */
  enhancePrompt?: boolean;
  /** Random seed (optional) */
  seed?: number;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnFirstFrame?: boolean;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnLastFrame?: boolean;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnFrameAtSecond?: number;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Lyria Music — Generate Music */
export interface LyriaMusicRequest {
  /** Sub-model: lyria-3.0-clip / lyria-3.0-pro */
  model: string;
  /** Style / mood / instruments (optional when lyrics is given) */
  prompt: string;
  /** Lyrics (optional); [verse] / [chorus] section tags supported */
  lyrics?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Tencent Mingmou Image — Text to Image */
export interface MingmouImageTextToImageRequest {
  /** Sub-model: mingmou-image-1.0 */
  model: string;
  /** Image description */
  prompt: string;
  /** Aspect ratio, e.g. 1:1 / 16:9 / 9:16 */
  aspectRatio?: string;
  /** Negative prompt / random seed / auto-enhance prompt (optional) */
  negativePrompt?: string;
  /** Negative prompt / random seed / auto-enhance prompt (optional) */
  seed?: number;
  /** Negative prompt / random seed / auto-enhance prompt (optional) */
  enhancePrompt?: boolean;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Tencent Mingmou — Image / First-Last Frame Video */
export interface MingmouImageToVideoRequest {
  /** Sub-model: mingmou-1.0 (see the sub-model table below) */
  model: string;
  /** Video description (optional; materials can drive generation) */
  prompt?: string;
  /** First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls */
  firstFrameUrl: string;
  /** Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition) */
  lastFrameUrl?: string;
  /** Negative prompt (optional) */
  negativePrompt?: string;
  /** Duration (sec), range depends on the sub-model (see table), default 5 */
  duration?: number;
  /** 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled */
  resolution?: string;
  /** Whether to auto-enhance the prompt (optional) */
  enhancePrompt?: boolean;
  /** Random seed (optional) */
  seed?: number;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnFirstFrame?: boolean;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnLastFrame?: boolean;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnFrameAtSecond?: number;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Tencent Mingmou — Text to Video */
export interface MingmouTextToVideoRequest {
  /** Sub-model: mingmou-1.0 (see the sub-model table below) */
  model: string;
  /** Video description (required for text-to-video) */
  prompt: string;
  /** Negative prompt (optional) */
  negativePrompt?: string;
  /** Duration (sec), range depends on the sub-model (see table), default 5 */
  duration?: number;
  /** 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled */
  resolution?: string;
  /** Aspect ratio, e.g. 16:9 / 9:16 / 1:1 */
  aspectRatio?: string;
  /** Whether to auto-enhance the prompt (optional) */
  enhancePrompt?: boolean;
  /** Random seed (optional) */
  seed?: number;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnFirstFrame?: boolean;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnLastFrame?: boolean;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnFrameAtSecond?: number;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** MiniMax Music — Generate Music */
export interface MinimaxMusicMusicRequest {
  /** Sub-model: minimax-music-3.0 / minimax-music-2.6 / minimax-music-2.5 / minimax-music-2.0 */
  model: string;
  /** Style / mood / instruments (optional when lyrics is given) */
  prompt: string;
  /** Lyrics (optional); [verse] / [chorus] section tags supported */
  lyrics?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** MiniMax — CF Super-res */
export interface MinimaxCfRequest {
  /** Fixed minimax-h3 */
  model?: string;
  /** Workflow; 1 of 3 on this page: cf-multi-reference / cf-mj / cf-fl2v. See the table below for what each does; none of these can be inferred from inputs — you must set it explicitly */
  workflowId: string;
  /** Required. Text description (the new engine always requires prompt — including image-to-video and first/last-frame, e.g. "gentle camera push-in, soft light") */
  prompt: string;
  /** Reference image URLs, up to 9 (alias: images). Only for cf-multi-reference / cf-mj, where it is required; not accepted by cf-fl2v */
  imageUrls?: Array<string>;
  /** First-frame keyframe image URL (alias: firstFrameImage). Only for cf-fl2v, where it is required */
  firstImage?: string;
  /** Last-frame keyframe image URL (optional, alias: lastFrameImage). Only for cf-fl2v; must accompany firstImage — passing last only returns invalid_request */
  lastImage?: string;
  /** Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (ratio x resolution tier determine the output size; see the size table) */
  ratio?: string;
  /** Resolution tier (CF super-res workflow): 2K / 4K, default 2K (480P/768P/1080P not accepted); priced above the standard tiers — see the pricing page */
  resolution?: string;
  /** Duration (sec) integer 4-15, default 4 (alias: seconds); cf-fl2v caps at 10 seconds */
  duration?: number;
  /** Reference video URLs, up to 3, as motion/style reference (alias: referenceVideo). Only for cf-multi-reference / cf-mj */
  referenceVideos?: Array<string>;
  /** Audio URLs, up to 3, for audio-guided generation (alias: referenceAudios). Only for cf-multi-reference / cf-mj */
  audioUrls?: Array<string>;
  /** Prompt enhancement (optional, boolean); defaults to on if omitted */
  promptEnhance?: boolean;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** MiniMax — First/Last Frame Video */
export interface MinimaxFl2vRequest {
  /** Fixed minimax-h3 */
  model?: string;
  /** Workflow; this page uses fl2v (omit to infer from inputs: firstImage->fl2v, imageUrls->multi-reference, none->text-to-video; CF super-res / 4-image / flexible-multi-ref / MJ cannot be inferred and must be set explicitly) */
  workflowId?: string;
  /** Required. Text description (the new engine always requires prompt — including image-to-video and first/last-frame, e.g. "gentle camera push-in, soft light") */
  prompt: string;
  /** First-frame keyframe image URL (required, alias: firstFrameImage); first-only pins the opening frame, the model free-runs the ending */
  firstImage: string;
  /** Last-frame keyframe image URL (optional, alias: lastFrameImage); must accompany firstImage — passing last only returns invalid_request */
  lastImage?: string;
  /** Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (ratio x resolution tier determine the output size; see the size table) */
  ratio?: string;
  /** Resolution tier (case-insensitive): 480P / 768P / 1080P, default 1080P; the unit price varies by tier — see the pricing page */
  resolution?: string;
  /** Duration (sec) integer 4~10, default 4 (alias: seconds) */
  duration?: number;
  /** Prompt enhancement (optional, boolean); defaults to on if omitted */
  promptEnhance?: boolean;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** MiniMax — Flexible Multi-reference */
export interface MinimaxLhMultiReferenceRequest {
  /** Fixed minimax-h3 */
  model?: string;
  /** Workflow; this page uses lh-multi-reference (omit to infer from inputs: firstImage->fl2v, imageUrls->multi-reference, none->text-to-video; CF super-res / 4-image / flexible-multi-ref / MJ cannot be inferred and must be set explicitly) */
  workflowId?: string;
  /** Required. Text description (the new engine always requires prompt — including image-to-video and first/last-frame, e.g. "gentle camera push-in, soft light") */
  prompt: string;
  /** Reference image URLs, up to 4 (alias: images) */
  imageUrls: Array<string>;
  /** Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (ratio x resolution tier determine the output size; see the size table) */
  ratio?: string;
  /** Resolution tier (case-insensitive): 480P / 768P, default 768P; the unit price varies by tier — see the pricing page */
  resolution?: string;
  /** Duration (sec) integer 4~10, default 4 (alias: seconds) */
  duration?: number;
  /** Prompt enhancement (optional, boolean); defaults to on if omitted */
  promptEnhance?: boolean;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** MiniMax — Multi-image Reference */
export interface MinimaxMultiReferenceRequest {
  /** Fixed minimax-h3 */
  model?: string;
  /** Workflow; 1 of 3 on this page: multi-reference / multi-reference-4 / mj. See the table below for what each does; omit it and inputs are inferred as multi-reference; the other values must be set explicitly */
  workflowId?: string;
  /** Required. Text description (the new engine always requires prompt — including image-to-video and first/last-frame, e.g. "gentle camera push-in, soft light") */
  prompt: string;
  /** Reference image URLs, up to 9 (alias: images) */
  imageUrls: Array<string>;
  /** Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (ratio x resolution tier determine the output size; see the size table) */
  ratio?: string;
  /** Resolution tier (case-insensitive): 480P / 768P / 1080P, default 1080P; the unit price varies by tier — see the pricing page */
  resolution?: string;
  /** Duration (sec) integer 4~15, default 4 (alias: seconds) */
  duration?: number;
  /** Reference video URLs, up to 3, as motion/style reference (aliases: referenceVideo (single) / videoUrls / videos) */
  referenceVideos?: Array<string>;
  /** Audio URLs, up to 3, for audio-guided generation (alias: referenceAudios) */
  audioUrls?: Array<string>;
  /** Prompt enhancement (optional, boolean); defaults to on if omitted */
  promptEnhance?: boolean;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** MiniMax — Text to Video */
export interface MinimaxTextToVideoRequest {
  /** Fixed minimax-h3 */
  model?: string;
  /** Workflow; this page uses text-to-video (omit to infer from inputs: firstImage->fl2v, imageUrls->multi-reference, none->text-to-video; CF super-res / 4-image / flexible-multi-ref / MJ cannot be inferred and must be set explicitly) */
  workflowId?: string;
  /** Required. Text description (the new engine always requires prompt — including image-to-video and first/last-frame, e.g. "gentle camera push-in, soft light") */
  prompt: string;
  /** Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (ratio x resolution tier determine the output size; see the size table) */
  ratio?: string;
  /** Resolution tier (case-insensitive): 480P / 768P / 1080P, default 1080P; the unit price varies by tier — see the pricing page */
  resolution?: string;
  /** Duration (sec) integer 4~15, default 4 (alias: seconds) */
  duration?: number;
  /** Prompt enhancement (optional, boolean); defaults to on if omitted */
  promptEnhance?: boolean;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Midjourney — Text to Image */
export interface MjTextToImageRequest {
  /** Sub-model: mj-v8.2 / mj-v8.1 / mj-v7 / mj-niji7 */
  model: string;
  /** Image description */
  prompt: string;
  /** Aspect ratio, e.g. 1:1 / 16:9 / 9:16 */
  aspectRatio?: string;
  /** Negative prompt / random seed / auto-enhance prompt (optional) */
  negativePrompt?: string;
  /** Negative prompt / random seed / auto-enhance prompt (optional) */
  seed?: number;
  /** Negative prompt / random seed / auto-enhance prompt (optional) */
  enhancePrompt?: boolean;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Mureka Music — Generate Music */
export interface MurekaMusicRequest {
  /** Sub-model: mureka-song-9 / mureka-song-8 */
  model: string;
  /** Style / mood / instruments (optional when lyrics is given) */
  prompt: string;
  /** Lyrics (required; generation fails without lyrics); [verse] / [chorus] section tags supported */
  lyrics: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Nano Banana — Image to Image */
export interface NanoImageToImageRequest {
  /** Same as above */
  model?: string;
  /** Image description */
  prompt: string;
  /** Reference image URL(s) */
  filesUrl: Array<string>;
  /** Number of images 1-4 */
  numImages?: number;
  /** Output ratio */
  aspectRatio?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Nano Banana — Synchronous call (Gemini protocol) */
export interface NanoSyncCallRequest {
  /** Model id in the URL path (tier mapping): gemini-2.5-flash-image (Nano, 1K) / gemini-3-pro-image-preview (Nano Pro, 1K/2K/4K) / gemini-3.1-flash-image-preview (Nano 2, 1K/2K/4K) */
  model: string;
  /** Native Gemini contents array; each item has role and parts[]. Text-to-image usually needs a single role="user" item. */
  contents: Array<unknown>;
  /** Generation config object; see the sub-fields below */
  generationConfig: Record<string, unknown>;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Nano Banana — multipart form upload (text-to-image / image-to-image) */
export interface NanoSyncCallMultipartRequest {
  /** Model id in the URL path (tier mapping): gemini-2.5-flash-image (Nano, 1K) / gemini-3-pro-image-preview (Nano Pro, 1K/2K/4K) / gemini-3.1-flash-image-preview (Nano 2). model comes from the URL path only, never a form field. */
  model: string;
  /** Text prompt: describes the image for text-to-image, or the edit instruction for image-to-image */
  prompt: string;
  /** Reference image file (for image-to-image). Repeat the field for up to 4 images: -F image=@a.png -F image=@b.png; omit for text-to-image. png / jpg / webp */
  image?: Uploadable;
  /** Number of images, max 4 (maps to generationConfig.candidateCount), default 1; charged per image (xN) and settled by the number of successful images */
  n?: number;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Nano Banana — Text to Image */
export interface NanoTextToImageRequest {
  /** nano-banana / -pro / -2 / -2.1 / -3, default nano-banana */
  model?: string;
  /** Image description */
  prompt: string;
  /** Number of images 1-4, default 1 */
  numImages?: number;
  /** Output ratio (banana/pro: 21:9 1:1 4:3 3:2 2:3 5:4 4:5 3:4 16:9 9:16 auto; nano-banana-2 / nano-banana-2.1 / nano-banana-3 also 1:4 1:8 4:1 8:1, and on nano-banana-2.1 / nano-banana-3 those four are 1K only) */
  aspectRatio?: string;
  /** Resolution: 1K / 2K / 4K, default 1K (nano-banana standard is 1K only; nano-banana-pro / nano-banana-2 / nano-banana-2.1 / nano-banana-3 support 2K/4K) */
  resolution?: string;
  /** Output format (optional) */
  outputFormat?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** PixVerse — Image / First-Last Frame Video */
export interface PixverseImageToVideoRequest {
  /** Sub-model: pixverse-v5.6 / pixverse-v6 / pixverse-c1 (see the sub-model table below) */
  model: string;
  /** Video description (optional; materials can drive generation) */
  prompt?: string;
  /** First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls */
  firstFrameUrl: string;
  /** Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition) */
  lastFrameUrl?: string;
  /** Negative prompt (optional) */
  negativePrompt?: string;
  /** Duration (sec), range depends on the sub-model (see table), default 5 */
  duration?: number;
  /** 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled */
  resolution?: string;
  /** Whether to generate audio, default false (only pixverse-v6 / pixverse-c1; billed at the audio tier) */
  generateAudio?: boolean;
  /** Whether to auto-enhance the prompt (optional) */
  enhancePrompt?: boolean;
  /** Random seed (optional) */
  seed?: number;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnFirstFrame?: boolean;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnLastFrame?: boolean;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnFrameAtSecond?: number;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** PixVerse — Text to Video */
export interface PixverseTextToVideoRequest {
  /** Sub-model: pixverse-v5.6 / pixverse-v6 / pixverse-c1 (see the sub-model table below) */
  model: string;
  /** Video description (required for text-to-video) */
  prompt: string;
  /** Negative prompt (optional) */
  negativePrompt?: string;
  /** Duration (sec), range depends on the sub-model (see table), default 5 */
  duration?: number;
  /** 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled */
  resolution?: string;
  /** Aspect ratio, e.g. 16:9 / 9:16 / 1:1 */
  aspectRatio?: string;
  /** Whether to generate audio, default false (only pixverse-v6 / pixverse-c1; billed at the audio tier) */
  generateAudio?: boolean;
  /** Whether to auto-enhance the prompt (optional) */
  enhancePrompt?: boolean;
  /** Random seed (optional) */
  seed?: number;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnFirstFrame?: boolean;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnLastFrame?: boolean;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnFrameAtSecond?: number;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Qwen ASR — Fast Recognition (Text) */
export interface QwenAsrFastRecognitionRequest {
  /** qwen3-asr-flash */
  model: string;
  /** Input audio file URL (replaces prompt; ASR has no prompt). */
  audioUrl: string;
  /** ⚠️ Input audio duration in seconds — drives billing. Default 5; always pass the real length or billing is badly underestimated. */
  duration: number;
  /** Completion webhook URL (optional). */
  webhookUrl?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Qwen ASR — File Transcription */
export interface QwenAsrFileTranscriptionRequest {
  /** fun-asr / fun-asr-mtl (multilingual) / qwen3-asr-flash-filetrans */
  model: string;
  /** Input audio file URL (replaces prompt; ASR has no prompt). */
  audioUrl: string;
  /** ⚠️ Input audio duration in seconds — drives billing. Default 5; always pass the real length or billing is badly underestimated. */
  duration: number;
  /** Completion webhook URL (optional). */
  webhookUrl?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Qwen Video — Image to Video */
export interface QwenVideoImageToVideoRequest {
  /** wan2.7-i2v / wan2.5-i2v-preview (audio on by default) / happyhorse-1.0-i2v / happyhorse-1.1-i2v / wan3.0-video / wan3.0-video-prime (all-in-one: pass imageUrls for image-to-video, lastFrameUrl for keyframes) / vidu/viduq3-pro_img2video (account not enabled, currently unavailable) */
  model: string;
  /** Input image URL(s), usually first image is used as the first frame. Note: jpg / png only, no webp. For wan2.7-i2v continuation the first item may be a .mp4/.mov clip. */
  imageUrls: Array<string>;
  /** Last frame URL (wan2.7-i2v first+last frame / continuation end frame) */
  lastFrameUrl?: string;
  /** Motion / camera prompt */
  prompt?: string;
  /** Duration in seconds, default 5, affects billing; wan2.5-preview only 5 / 10; happyhorse 3-15; wan3.0-video/prime 2-30 (pass -1 for smart duration) */
  duration?: number;
  /** Ratio / resolution mapping: 16:9 and 9:16 usually map to 1080P; 1:1 maps to 720P; 4:3/3:4 map to 480P */
  aspectRatio?: string;
  /** Generate video with audio when supported */
  audio?: boolean;
  /** Optional audio URL */
  audioUrl?: string;
  /** Completion webhook URL */
  webhookUrl?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Qwen Video — Reference to Video */
export interface QwenVideoReferenceToVideoRequest {
  /** wan2.7-r2v / happyhorse-1.0-r2v / happyhorse-1.1-r2v / wan3.0-video / wan3.0-video-prime (all-in-one: pass reference imageUrls for reference-to-video) */
  model: string;
  /** Reference image URL(s). Note: jpg / png only, no webp. happyhorse accepts 1-9 images; reference the Nth with [Image N] in the prompt */
  imageUrls: Array<string>;
  /** Video prompt / guidance instruction */
  prompt?: string;
  /** Duration in seconds, default 5, affects billing; happyhorse 3-15; wan3.0-video/prime 2-30 (pass -1 for smart duration) */
  duration?: number;
  /** Ratio / resolution mapping; happyhorse also supports 4:5 / 5:4 / 9:21 / 21:9 */
  aspectRatio?: string;
  /** Completion webhook URL */
  webhookUrl?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Qwen Video — Text to Video */
export interface QwenVideoTextToVideoRequest {
  /** wan2.7-t2v / wan2.5-t2v-preview / happyhorse-1.0-t2v / happyhorse-1.1-t2v / wan3.0-video / wan3.0-video-prime (all-in-one: no payload = text-to-video) */
  model: string;
  /** Video prompt */
  prompt: string;
  /** Duration in seconds, default 5, affects billing; wan2.5-preview supports only 5 / 10; wan3.0-video/prime 2-30 (pass -1 for smart duration) */
  duration?: number;
  /** Ratio / resolution mapping: 16:9 and 9:16 usually map to 1080P; 1:1 maps to 720P */
  aspectRatio?: string;
  /** Negative prompt */
  negativePrompt?: string;
  /** Whether to extend the prompt, default true */
  promptExtend?: boolean;
  /** Optional audio URL when supported */
  audioUrl?: string;
  /** Completion webhook URL */
  webhookUrl?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Qwen Video — Video Editing */
export interface QwenVideoVideoEditRequest {
  /** wan2.7-videoedit / happyhorse-1.0-video-edit */
  model: string;
  /** Edit instruction */
  prompt: string;
  /** First item is the source video URL (required, 2-10s, mp4/mov, <=100MB); the rest are reference images for local replacement (jpg/png; wan2.7 <=4, happyhorse <=5) */
  imageUrls?: Array<string>;
  /** Output duration in seconds; default = same as input, truncates only within [2,10]. Post-paid: final charge follows real usage, not this value */
  duration?: number;
  /** Ratio / resolution mapping */
  aspectRatio?: string;
  /** Completion webhook URL */
  webhookUrl?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Qwen Image — Image Editing */
export interface QwenImageEditRequest {
  /** qwen-image-edit-plus / wan2.5-i2i-preview */
  model: string;
  /** Edit instruction */
  prompt: string;
  /** Image URL(s) to edit */
  imageUrls: Array<string>;
  /** Output ratio */
  aspectRatio?: string;
  /** Number of images, default 1 */
  numImages?: number;
  /** Completion webhook URL */
  webhookUrl?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Qwen Image — Text to Image */
export interface QwenTextToImageRequest {
  /** qwen-image / qwen-image-plus / qwen-image-2.0 / qwen-image-2.0-pro / qwen-image-max / qwen-image-plus-2026-01-09 / wan2.7-image / wan2.7-image-pro / wan2.5-t2i-preview */
  model: string;
  /** Image description */
  prompt: string;
  /** Output ratio: 1:1 / 16:9 / 9:16 / 4:3 / 3:4 / 2:3 / 3:2 / 21:9 */
  aspectRatio?: string;
  /** Number of images, default 1 (affects billing) */
  numImages?: number;
  /** Negative prompt */
  negativePrompt?: string;
  /** Whether to extend the prompt, default true */
  promptExtend?: boolean;
  /** Completion webhook URL */
  webhookUrl?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Seedance 2 — First/Last Frame Video */
export interface Seedance2FramesRequest {
  /** Fixed seedance2 */
  model?: string;
  /** First-frame image URL (required) */
  firstFrameUrl: string;
  /** Last-frame image URL (optional; produces a first-to-last transition) */
  lastFrameUrl?: string;
  /** Transition / camera description (optional) */
  prompt?: string;
  /** Duration (sec) 4-15, default 5 (alias duration) */
  seconds?: number;
  /** Resolution 480p / 720p, default 720p */
  resolution?: string;
  /** Whether to generate audio, default false */
  generateAudio?: boolean;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Seedance 2 — Image to Video */
export interface Seedance2ImageToVideoRequest {
  /** Fixed seedance2 */
  model?: string;
  /** Video description (optional for image-to-video) */
  prompt?: string;
  /** Reference image URL array (<=2, must be publicly reachable) */
  imageUrls?: Array<unknown>;
  /** Duration (sec) 4-15, default 5 */
  seconds?: number;
  /** Resolution 480p / 720p, default 720p */
  resolution?: string;
  /** Whether to generate audio, default false */
  generateAudio?: boolean;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Seedance 2 — Seedance 1.0 (Text / Image) */
export interface Seedance2Seedance10Request {
  /** Sub-model: seedance-1.0-pro / seedance-1.0-pro-fast */
  model: string;
  /** Video description (required for text-to-video, optional with images) */
  prompt?: string;
  /** Duration (sec) 3-10, default 5 (alias duration) */
  seconds?: number;
  /** 480P / 720P / 1080P / 2K / 4K, default 720P */
  resolution?: string;
  /** Aspect ratio, e.g. 16:9 / 9:16 / 1:1 (image mode follows the first frame) */
  ratio?: string;
  /** Image mode: ≤2 images used as first / last frame in order (or pass firstFrameUrl / lastFrameUrl) */
  imageUrls?: Array<unknown>;
  /** First / last frame image URL (optional) */
  firstFrameUrl?: string;
  /** First / last frame image URL (optional) */
  lastFrameUrl?: string;
  /** Random seed (optional) */
  seed?: number;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Seedance 2 — Text to Video */
export interface Seedance2TextToVideoRequest {
  /** Fixed seedance2 (default) */
  model?: string;
  /** Video description */
  prompt: string;
  /** Duration (sec) 4-15, default 5 (alias duration) */
  seconds?: number;
  /** Resolution 480p / 720p, default 720p (1080p downgrades to 720p) */
  resolution?: string;
  /** Ratio auto / 21:9 / 16:9 / 4:3 / 1:1 / 3:4 / 9:16 (or use size) */
  ratio?: string;
  /** Pixel size e.g. 1280x720 (or use ratio) */
  size?: string;
  /** Whether to generate audio, default false */
  generateAudio?: boolean;
  /** Random seed (optional) */
  seed?: number;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Seedream — Reference to Image */
export interface SeedreamImageToImageRequest {
  /** Sub-model: seedream-5.0-pro / seedream-5.0-lite / seedream-4.5 / seedream-4.0 */
  model: string;
  /** Image description (optional) */
  prompt?: string;
  /** Reference image URL array (publicly reachable); limit per the table */
  imageUrls: Array<unknown>;
  /** 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by seedream-5.0-pro / seedream-5.0-lite / seedream-4.5 / seedream-4.0 (others use the default output and reject it) */
  resolution?: string;
  /** Aspect ratio, e.g. 1:1 / 16:9 / 9:16 */
  aspectRatio?: string;
  /** Negative prompt / random seed / auto-enhance prompt (optional) */
  negativePrompt?: string;
  /** Negative prompt / random seed / auto-enhance prompt (optional) */
  seed?: number;
  /** Negative prompt / random seed / auto-enhance prompt (optional) */
  enhancePrompt?: boolean;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Seedream — Text to Image */
export interface SeedreamTextToImageRequest {
  /** Sub-model: seedream-5.0-pro / seedream-5.0-lite / seedream-4.5 / seedream-4.0 */
  model: string;
  /** Image description */
  prompt: string;
  /** 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by seedream-5.0-pro / seedream-5.0-lite / seedream-4.5 / seedream-4.0 (others use the default output and reject it) */
  resolution?: string;
  /** Aspect ratio, e.g. 1:1 / 16:9 / 9:16 */
  aspectRatio?: string;
  /** Negative prompt / random seed / auto-enhance prompt (optional) */
  negativePrompt?: string;
  /** Negative prompt / random seed / auto-enhance prompt (optional) */
  seed?: number;
  /** Negative prompt / random seed / auto-enhance prompt (optional) */
  enhancePrompt?: boolean;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** GPT-Image — Image to Image */
export interface SoraImageToImageRequest {
  /** gpt-image-1 / gpt-image-1.5 / gpt-image-2 / gpt-image-2.5-flare / gpt-image-2.5-sunburst */
  model: string;
  /** Image description (1–4000 chars) */
  prompt: string;
  /** Reference image URL(s) */
  filesUrl: Array<string>;
  /** Prefer official pixel sizes (default 1024x1024). Square 1024x1024 / 2048x2048(2K); landscape 1536x1024 / 1792x1024 / 1920x1080 / 2048x1152(2K) / 3840x2160(4K); portrait 1024x1536 / 1024x1792 / 1080x1920 / 2160x3840(4K). Ratio aliases 1:1 / 2:3 / 3:2 / 16:9 / 9:16 are legacy-only (not recommended); invalid/missing falls back to 1024x1024 */
  size?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** GPT-Image — Synchronous call (GPT-Image) */
export interface SoraSyncCallRequest {
  /** gpt-image-1 / gpt-image-1.5 / gpt-image-2 / gpt-image-2.5-flare / gpt-image-2.5-sunburst */
  model: string;
  /** Image description */
  prompt: string;
  /** Output size (official pixels, default 1024x1024) */
  size?: string;
  /** url (a stable, long-lived link on our CDN — it does not expire shortly after generation) or b64_json (inline image data; gpt-image-1 often returns this) */
  response_format?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** GPT-Image — Image-to-image (edits) */
export interface SoraSyncCallEditsRequest {
  /** gpt-image-1 / gpt-image-1.5 / gpt-image-2 / gpt-image-2.5-flare / gpt-image-2.5-sunburst */
  model: string;
  /** Reference image file(s) (repeat the image[] field for multiple). png / jpg / webp */
  image: Array<Uploadable>;
  /** Edit / redraw description */
  prompt: string;
  /** Optional. Inpainting mask (transparent area = region to redraw); must match the reference image size */
  mask?: Uploadable;
  /** Output size (official pixels, default 1024x1024) */
  size?: string;
  /** url (our CDN link) or b64_json (inline image data) */
  response_format?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** GPT-Image — Image variations */
export interface SoraSyncCallVariationsRequest {
  /** gpt-image-1 / gpt-image-1.5 / gpt-image-2 / gpt-image-2.5-flare / gpt-image-2.5-sunburst */
  model: string;
  /** Reference image file (single). png / jpg / webp */
  image: Array<Uploadable>;
  /** Output size (official pixels, default 1024x1024) */
  size?: string;
  /** url (our CDN link) or b64_json (inline image data) */
  response_format?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** GPT-Image — Text to Image */
export interface SoraTextToImageRequest {
  /** gpt-image-1 / gpt-image-1.5 / gpt-image-2 / gpt-image-2.5-flare / gpt-image-2.5-sunburst */
  model: string;
  /** Image description (1–4000 chars) */
  prompt: string;
  /** Prefer official pixel sizes (default 1024x1024). Square 1024x1024 / 2048x2048(2K); landscape 1536x1024 / 1792x1024 / 1920x1080 / 2048x1152(2K) / 3840x2160(4K); portrait 1024x1536 / 1024x1792 / 1080x1920 / 2160x3840(4K). Ratio aliases 1:1 / 2:3 / 3:2 / 16:9 / 9:16 are legacy-only (not recommended); invalid/missing falls back to 1024x1024 */
  size?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Sora 2 — Image to Video */
export interface Sora2ImageToVideoRequest {
  /** Fixed sora-2 */
  model?: string;
  /** Video description */
  prompt: string;
  /** Input image URL */
  url: string;
  /** Ratio 16:9 / 9:16 */
  aspectRatio?: string;
  /** Duration (sec) 4 / 8 / 12 */
  duration?: number;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Sora 2 — Text to Video */
export interface Sora2TextToVideoRequest {
  /** Fixed sora-2 */
  model?: string;
  /** Video description */
  prompt: string;
  /** Ratio 16:9 / 9:16, default 9:16 */
  aspectRatio?: string;
  /** Duration (sec) 4 / 8 / 12, default 8 */
  duration?: number;
  /** small / large (no billing impact) */
  size?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Suno — Add Instrumental */
export interface SunoAddInstrumentalRequest {
  /** Model version (v6 recommended) */
  model: string;
  /** Source clip ID */
  clipId: string;
  /** Start second of the section */
  rangeStartS: number;
  /** End second of the section */
  rangeEndS: number;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Suno — Add Vocals */
export interface SunoAddVocalsRequest {
  /** Model version (v6 recommended) */
  model: string;
  /** Source clip ID */
  clipId: string;
  /** Start second of the section */
  rangeStartS: number;
  /** End second of the section */
  rangeEndS: number;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Suno — Adjust Speed */
export interface SunoAdjustSpeedRequest {
  /** Source clip ID */
  clipId: string;
  /** Speed multiplier, 0.25-4.0 (1.0 = original) */
  speedMultiplier: number;
  /** Keep original pitch (true recommended) */
  keepPitch?: boolean;
  /** New title (optional) */
  title?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Suno — Crop */
export interface SunoAudioCropRequest {
  /** Source clip ID */
  clipId: string;
  /** Crop start second */
  cropStartS: number;
  /** Crop end second */
  cropEndS: number;
  /** false = keep selection (default) / true = remove selection */
  isCropRemove?: boolean;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Suno — Fade In / Out */
export interface SunoAudioFadeRequest {
  /** Source clip ID */
  clipId: string;
  /** Fade-in end time (seconds); either this or fadeOutTime */
  fadeInTime?: number;
  /** Fade-out start time (seconds); either this or fadeInTime */
  fadeOutTime?: number;
  /** Title after the op (optional) */
  title?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Suno — Cover */
export interface SunoCoverRequest {
  /** Model version (v6 recommended) */
  model: string;
  /** ID of the clip to cover */
  clipId: string;
  /** Custom mode: when true, prompt is exact lyrics; when false, a style description */
  customMode?: boolean;
  /** Style / rework description, e.g. "make it a female reggae voice" */
  prompt?: string;
  /** Target style tags, e.g. Hip-Hop/Rap, Happy */
  tags?: string;
  /** Song title */
  title?: string;
  /** Vocal gender: m (male) / f (female) */
  vocalGender?: "m" | "f";
  /** Instrumental only (no vocals), default false */
  makeInstrumental?: boolean;
  /** Style weight; higher sticks closer to tags */
  styleWeight?: number;
  /** Original-audio influence weight (for audio-based tasks) */
  audioWeight?: number;
  /** Creativity / weirdness; higher is bolder */
  weirdnessConstraint?: number;
  /** Voice persona ID (sing with a persona) */
  personaId?: string;
  /** Reference clip ID for style */
  artistClipId?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Suno — Create New Music */
export interface SunoCreateRequest {
  /** Model version: v6 (v6 Pro — strongest and most balanced, recommended default) / v6-mini (lighter, less resource-hungry) / v6-wild (better for experimental, wilder styles). Legacy v55 / v50 / v45+ / v45 / v45-lite / v40 are still accepted but always run as v6 Pro; to use mini / wild you must pass v6-mini / v6-wild explicitly. */
  model: string;
  /** Style description, or exact lyrics in custom mode */
  prompt?: string;
  /** Style tags, e.g. Pop, Upbeat */
  tags?: string;
  /** Song title */
  title?: string;
  /** Custom mode: when true, prompt is exact lyrics; when false, a style description */
  customMode?: boolean;
  /** Style tags to exclude */
  negativeTags?: string | Array<unknown>;
  /** Vocal gender: m (male) / f (female) */
  vocalGender?: "m" | "f";
  /** Instrumental only (no vocals), default false */
  makeInstrumental?: boolean;
  /** Style weight; higher sticks closer to tags */
  styleWeight?: number;
  /** Original-audio influence weight (for audio-based tasks) */
  audioWeight?: number;
  /** Creativity / weirdness; higher is bolder */
  weirdnessConstraint?: number;
  /** Voice persona ID (sing with a persona) */
  personaId?: string;
  /** Reference clip ID for style */
  artistClipId?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Suno — Custom Model */
export interface SunoCustomModelRequest {
  /** Array of training audio URLs (>=6 downloadable links) */
  audioUrl: Array<string>;
  /** Custom model name */
  name: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Suno — Song Download */
export interface SunoDownloadRequest {
  /** Song clip ID. Exactly one of clipId / url / taskId is required (if several are sent, priority is clipId > url > taskId) */
  clipId?: string;
  /** Suno song page URL, e.g. https://suno.com/song/<clipId>; the ID is extracted automatically (one of the three) */
  url?: string;
  /** One of your suno task IDs (the one returned on submit and used with GET /api/octoway/info/suno?id=); the clip ID is resolved from that task automatically (one of the three). If the task result is queryable, it is downloadable — ownership is not checked here either. For export tasks (mp4 / wav / timeline / downbeats) that have no clip list, the clip ID submitted with the task is used */
  taskId?: string;
  /** Used with taskId: a generation task usually yields 2 songs — pick which one (0-based, default 0). One call downloads one song; if out of range, the error tells you how many songs the task actually has */
  clipIndex?: number;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Suno — Export MP4 / WAV / Timeline / Downbeats */
export interface SunoExportRequest {
  /** Source clip ID */
  clipId: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Suno — Extend Song */
export interface SunoExtendRequest {
  /** Model version (v6 recommended) */
  model: string;
  /** ID of the clip to extend */
  clipId: string;
  /** Second to continue from */
  continueAt?: number;
  /** Style weight; higher sticks closer to tags */
  styleWeight?: number;
  /** Original-audio influence weight (for audio-based tasks) */
  audioWeight?: number;
  /** Creativity / weirdness; higher is bolder */
  weirdnessConstraint?: number;
  /** Voice persona ID (sing with a persona) */
  personaId?: string;
  /** Reference clip ID for style */
  artistClipId?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Suno — Get Instrument Stems (MIDI) */
export interface SunoGenStemAllRequest {
  /** ID of the song clip to split */
  clipId: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Suno — Vocal + Instrumental Split */
export interface SunoGenStemTwoRequest {
  /** ID of the song clip to split */
  clipId: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Suno — Cover Image */
export interface SunoImageGenerateRequest {
  /** Cover image description */
  prompt: string;
  /** basic (default, 2) / advanced (80) */
  imageGenCategory?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Suno — Generate from Inspiration */
export interface SunoInspirationRequest {
  /** Model version (v6 recommended) */
  model: string;
  /** Inspiration playlist ID (from playlist_create) */
  playlistId: string;
  /** Optional extra style description */
  prompt?: string;
  /** Vox Persona mode (optional): with artistClipId + personaStyle="vox" to sing with a voice persona */
  personaId?: string;
  /** Style weight; higher sticks closer to tags */
  styleWeight?: number;
  /** Original-audio influence weight (for audio-based tasks) */
  audioWeight?: number;
  /** Creativity / weirdness; higher is bolder */
  weirdnessConstraint?: number;
  /** Reference clip ID for style */
  artistClipId?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Suno — Generate Lyrics */
export interface SunoLyricsRequest {
  /** Lyric theme description */
  prompt: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Suno — Mashup Two Songs */
export interface SunoMashupRequest {
  /** Model version (v6 recommended) */
  model: string;
  /** The two clip IDs to mash up (exactly 2) */
  mashupClipIds: Array<unknown>;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Suno — Merge Two Lyrics */
export interface SunoMashupLyricsRequest {
  /** First lyrics text */
  lyricsA: string;
  /** Second lyrics text */
  lyricsB: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Suno — MIDI Download */
export interface SunoMidiRequest {
  /** Must be a clipId returned by gen_stem_all on your own account */
  clipId: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Suno — Voice Persona */
export interface SunoPersonaRequest {
  /** Source clip ID providing the voice */
  clipId: string;
  /** Persona name */
  name: string;
  /** Persona description, e.g. "soulful R&B voice" */
  description?: string;
  /** Whether the persona is public, default false */
  is_public?: boolean;
  /** Persona type, e.g. vox (voice) */
  persona_type?: string;
  /** Vox audio ID (source for extracting the voice) */
  vox_audio_id?: string;
  /** Vocal segment start (seconds) */
  vocal_start_s?: number;
  /** Vocal segment end (seconds) */
  vocal_end_s?: number;
  /** Style description, e.g. "soulful vocals, R&B, smooth harmonies" */
  user_input_styles?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Suno — Create Inspiration Playlist */
export interface SunoPlaylistCreateRequest {
  /** Inspiration clip IDs (1-4, same account; used as account anchor) */
  clipIds: Array<unknown>;
  /** Playlist name, default "Untitled" */
  name?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Suno — Remaster */
export interface SunoRemasterRequest {
  /** ID of the clip to remaster */
  clipId: string;
  /** chirp-carp (V5, recommended) / chirp-bass (V4.5+) */
  modelName: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Suno — Replace & Auto-merge */
export interface SunoReplaceAutoRequest {
  /** Task ID the source song belongs to — source: the taskId returned by the prior generation task (that response’s data.id) */
  taskId: string;
  /** Source song clip ID to edit — source: a song id from that taskId’s result (becomes this edit’s edit_session_id) */
  clipId: string;
  /** Start second of the section to replace — source: chosen by you, must fall within the source track */
  rangeStartS: number;
  /** End second of the section to replace — source: chosen by you, must be greater than rangeStartS */
  rangeEndS: number;
  /** New lyrics for the replaced section — source: your input (echoed to result concat_history.infill_lyrics) */
  infillLyrics: string;
  /** Style tags — source: your input, shapes the replaced section’s style (written to result metadata.tags) */
  tags?: string;
  /** New song title — source: your input (echoed in data.param.title; the finished song.title may keep the original name) */
  title?: string;
  /** smart (default, smart stitching) / classic / fixed — source: your choice */
  infillType?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Suno — Merge Clips */
export interface SunoReplaceMergeRequest {
  /** Clip ID to merge */
  clipId: string;
  /** Edit session ID (from a replace_section task) */
  editSessionId: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Suno — Replace Section */
export interface SunoReplaceSectionRequest {
  /** Task ID the source song belongs to */
  taskId: string;
  /** Source song clip ID */
  clipId: string;
  /** Start second of the section to replace */
  rangeStartS: number;
  /** End second of the section to replace */
  rangeEndS: number;
  /** New lyrics for the replaced section */
  infillLyrics: string;
  /** Style tags */
  tags?: string;
  /** Song title */
  title?: string;
  /** smart (default) / classic / fixed */
  infillType?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Suno — Sample */
export interface SunoSampleRequest {
  /** Model version (v6 recommended) */
  model: string;
  /** Source clip ID */
  clipId: string;
  /** Sample start second */
  rangeStartS: number;
  /** Sample end second */
  rangeEndS: number;
  /** Style weight; higher sticks closer to tags */
  styleWeight?: number;
  /** Original-audio influence weight (for audio-based tasks) */
  audioWeight?: number;
  /** Creativity / weirdness; higher is bolder */
  weirdnessConstraint?: number;
  /** Voice persona ID (sing with a persona) */
  personaId?: string;
  /** Reference clip ID for style */
  artistClipId?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Suno — Generate Sound Effect */
export interface SunoSoundRequest {
  /** Model version (v6 recommended) */
  model: string;
  /** Sound object with sub-fields description / type / key / bpm (see below) */
  sound: Record<string, unknown>;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Suno — Upload Audio */
export interface SunoUploadRequest {
  /** Downloadable audio URL */
  audioUrl: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Suno — Cover Uploaded Audio */
export interface SunoUploadCoverRequest {
  /** Model version (v6 recommended) */
  model: string;
  /** Downloadable URL of your uploaded audio */
  audioUrl: string;
  /** Custom mode: when true, prompt is exact lyrics; when false, a style description */
  customMode?: boolean;
  /** Style / rework description, e.g. "make it a female reggae voice" */
  prompt?: string;
  /** Target style tags, e.g. Hip-Hop/Rap, Happy */
  tags?: string;
  /** Song title */
  title?: string;
  /** Vocal gender: m (male) / f (female) */
  vocalGender?: "m" | "f";
  /** Instrumental only (no vocals), default false */
  makeInstrumental?: boolean;
  /** Style weight; higher sticks closer to tags */
  styleWeight?: number;
  /** Original-audio influence weight (for audio-based tasks) */
  audioWeight?: number;
  /** Creativity / weirdness; higher is bolder */
  weirdnessConstraint?: number;
  /** Voice persona ID (sing with a persona) */
  personaId?: string;
  /** Reference clip ID for style */
  artistClipId?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Suno — Extend Uploaded Audio */
export interface SunoUploadExtendRequest {
  /** Model version (v6 recommended) */
  model: string;
  /** Downloadable URL of your uploaded audio */
  audioUrl: string;
  /** Second in the uploaded audio to continue from */
  continueAt?: number;
  /** Custom mode: when true, prompt is exact lyrics; when false, a style description */
  customMode?: boolean;
  /** Style description or lyrics (depends on customMode) */
  prompt?: string;
  /** Style tags, e.g. Happy, Party */
  tags?: string;
  /** Style tags to exclude */
  negativeTags?: string | Array<unknown>;
  /** Song title */
  title?: string;
  /** Instrumental only (no vocals), default false */
  makeInstrumental?: boolean;
  /** Style weight; higher sticks closer to tags */
  styleWeight?: number;
  /** Original-audio influence weight (for audio-based tasks) */
  audioWeight?: number;
  /** Creativity / weirdness; higher is bolder */
  weirdnessConstraint?: number;
  /** Voice persona ID (sing with a persona) */
  personaId?: string;
  /** Reference clip ID for style */
  artistClipId?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Suno — Enhance Tags */
export interface SunoUpsampleTagsRequest {
  /** Style tags/description to enhance */
  prompt: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Suno — Reuse Style with New Lyrics */
export interface SunoUseStylesLyricsRequest {
  /** Model version (v6 recommended) */
  model: string;
  /** Source clip ID providing the style */
  clipId: string;
  /** New lyrics */
  prompt: string;
  /** Style weight; higher sticks closer to tags */
  styleWeight?: number;
  /** Original-audio influence weight (for audio-based tasks) */
  audioWeight?: number;
  /** Creativity / weirdness; higher is bolder */
  weirdnessConstraint?: number;
  /** Voice persona ID (sing with a persona) */
  personaId?: string;
  /** Reference clip ID for style */
  artistClipId?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Suno — Standalone Video */
export interface SunoVideoStandaloneRequest {
  /** Video scene description */
  prompt: string;
  /** Duration (sec), 5-30, default 5 */
  duration?: number;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Suno — Voice Persona ②: Complete */
export interface SunoVoicePersonaCompleteRequest {
  /** Session taskId returned by voicePersona_init */
  taskId: string;
  /** URL of the recording reading the verification phrase */
  verificationAudioUrl: string;
  /** Persona name */
  name: string;
  /** Persona description (optional) */
  description?: string;
  /** Whether the persona is public, default false */
  isPublic?: boolean;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Suno — Voice Persona ①: Init */
export interface SunoVoicePersonaInitRequest {
  /** Downloadable URL of your voice audio (WAV/MP3) */
  voiceAudioUrl: string;
  /** Verification-phrase language: zh/en/ja/ko/es/fr/de/pt/ru/hi */
  language: string;
  /** Vocal extraction start second, default 0 */
  vocalStartS?: number;
  /** Vocal extraction end second, default auto-detected */
  vocalEndS?: number;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Text to speech */
export interface TtsSynthesizeRequest {
  /** Text to synthesize (long text is auto-segmented and stitched); up to ~256KB. Mutually exclusive with segments */
  text?: string;
  /** Per-sentence rate / pitch / volume — see “Per-sentence control”. Mutually exclusive with text, max 200 segments */
  segments?: Array<unknown>;
  /** Voice — use a shortName from GET /v1/tts/voices; if set it must be a supported voice */
  voice?: string;
  /** Output format: mp3 (default) / mp3-high / webm (web playback, max 2000 chars per request) — see “Output formats” */
  format?: string;
  /** Rate: x-slow / slow / medium / fast / x-fast / default, or percentage +40% / -20%, or a multiplier like 1.0 */
  rate?: string;
  /** Pitch: x-low ~ x-high / default, or a signed offset +2st / -5Hz / +10%, or an absolute value like 150Hz */
  pitch?: string;
  /** Volume: silent / x-soft / soft / medium / loud / x-loud / default, or +20% / +6dB / 0–100 */
  volume?: string;
  /** Also return an SRT subtitle strictly aligned to the audio — see “Subtitles”. No extra charge */
  subtitle?: boolean;
  /** Omit (or edge) for the default channel described in this table; set a Qwen model id to switch — its params are in the “Qwen models” tab. Case-sensitive */
  model?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Google Veo — Text to Video (Fast) */
export interface VeoFastRequest {
  /** veo-3.1-fast */
  model: string;
  /** Video description */
  prompt: string;
  /** Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (each maps to a fixed resolution; see the size table; resolution auto-selected, no extra charge) */
  aspectRatio?: string;
  /** Duration (sec) 4 / 6 / 8, default 6 */
  duration?: number;
  /** 720P by default; true outputs 1080P (extra +20) */
  hd?: boolean;
  /** Translate the prompt, default false */
  enableTranslation?: boolean;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Google Veo — First/Last Frame Video */
export interface VeoFramesRequest {
  /** veo-3.1 / veo-3.1-fast */
  model: string;
  /** First frame image URL */
  firstFrameUrl: string;
  /** Last frame image URL */
  lastFrameUrl: string;
  /** Transition description */
  prompt?: string;
  /** Duration (sec) 4 / 6 / 8 */
  duration?: number;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Google Veo — Image to Video */
export interface VeoImageToVideoRequest {
  /** veo-3.1-standard */
  model: string;
  /** Input images (required) */
  imageUrls: Array<string>;
  /** Video description */
  prompt?: string;
  /** Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (each maps to a fixed resolution; see the size table; resolution auto-selected, no extra charge) */
  aspectRatio?: string;
  /** Duration (sec) 4 / 6 / 8, default 6 */
  duration?: number;
  /** Translate the prompt, default false */
  enableTranslation?: boolean;
  /** Extend the input image, default false */
  enableExtendImg?: boolean;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Google Veo — Text to Video (Standard) */
export interface VeoTextToVideoRequest {
  /** veo-3.1 */
  model: string;
  /** Video description */
  prompt: string;
  /** Aspect ratio, 1 of 8: 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 3:2 / 2:3 / 21:9, default 16:9 (each maps to a fixed resolution; see the size table; resolution auto-selected, no extra charge) */
  aspectRatio?: string;
  /** Duration (sec) 4 / 6 / 8, default 6 */
  duration?: number;
  /** 1080P output (extra +20) */
  hd?: boolean;
  /** Translate the prompt, default false */
  enableTranslation?: boolean;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Vidu Image — Reference to Image */
export interface ViduImageImageToImageRequest {
  /** Sub-model: vidu-image-q2 */
  model: string;
  /** Image description (optional) */
  prompt?: string;
  /** Reference image URL array (publicly reachable); limit per the table */
  imageUrls: Array<unknown>;
  /** 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by vidu-image-q2 (others use the default output and reject it) */
  resolution?: string;
  /** Aspect ratio, e.g. 1:1 / 16:9 / 9:16 */
  aspectRatio?: string;
  /** Negative prompt / random seed / auto-enhance prompt (optional) */
  negativePrompt?: string;
  /** Negative prompt / random seed / auto-enhance prompt (optional) */
  seed?: number;
  /** Negative prompt / random seed / auto-enhance prompt (optional) */
  enhancePrompt?: boolean;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Vidu Image — Text to Image */
export interface ViduImageTextToImageRequest {
  /** Sub-model: vidu-image-q2 */
  model: string;
  /** Image description */
  prompt: string;
  /** 1K / 2K / 4K, only tiers priced in the table, default = lowest tier; accepted only by vidu-image-q2 (others use the default output and reject it) */
  resolution?: string;
  /** Aspect ratio, e.g. 1:1 / 16:9 / 9:16 */
  aspectRatio?: string;
  /** Negative prompt / random seed / auto-enhance prompt (optional) */
  negativePrompt?: string;
  /** Negative prompt / random seed / auto-enhance prompt (optional) */
  seed?: number;
  /** Negative prompt / random seed / auto-enhance prompt (optional) */
  enhancePrompt?: boolean;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Vidu — Image / First-Last Frame Video */
export interface ViduImageToVideoRequest {
  /** Sub-model: vidu-q4-preview / vidu-q3-pro / vidu-q3-turbo / vidu-q2-pro / vidu-q2-turbo (see the sub-model table below) */
  model: string;
  /** Video description (optional; materials can drive generation) */
  prompt?: string;
  /** First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls */
  firstFrameUrl: string;
  /** Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition) */
  lastFrameUrl?: string;
  /** Negative prompt (optional) */
  negativePrompt?: string;
  /** Duration (sec), range depends on the sub-model (see table), default 5 */
  duration?: number;
  /** 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled */
  resolution?: string;
  /** Whether to auto-enhance the prompt (optional) */
  enhancePrompt?: boolean;
  /** Random seed (optional) */
  seed?: number;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnFirstFrame?: boolean;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnLastFrame?: boolean;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnFrameAtSecond?: number;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Vidu — Reference to Video */
export interface ViduReferenceToVideoRequest {
  /** Sub-model: vidu-q4-preview / vidu-q3 / vidu-q3-turbo / vidu-q3-mix / vidu-q3-ad / vidu-q3-drama / vidu-q2 / vidu-q2-pro (see the sub-model table below) */
  model: string;
  /** Video description (optional; materials can drive generation) */
  prompt?: string;
  /** Reference image URL array (≤7, publicly reachable); send at least one of imageUrls / videoUrls */
  imageUrls?: Array<unknown>;
  /** Negative prompt (optional) */
  negativePrompt?: string;
  /** Duration (sec), range depends on the sub-model (see table), default 5 */
  duration?: number;
  /** 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled */
  resolution?: string;
  /** Aspect ratio, e.g. 16:9 / 9:16 / 1:1 */
  aspectRatio?: string;
  /** Whether to auto-enhance the prompt (optional) */
  enhancePrompt?: boolean;
  /** Random seed (optional) */
  seed?: number;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnFirstFrame?: boolean;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnLastFrame?: boolean;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnFrameAtSecond?: number;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Vidu — Text to Video */
export interface ViduTextToVideoRequest {
  /** Sub-model: vidu-q3-pro / vidu-q3-turbo / vidu-q2 (see the sub-model table below) */
  model: string;
  /** Video description (required for text-to-video) */
  prompt: string;
  /** Negative prompt (optional) */
  negativePrompt?: string;
  /** Duration (sec), range depends on the sub-model (see table), default 5 */
  duration?: number;
  /** 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled */
  resolution?: string;
  /** Aspect ratio, e.g. 16:9 / 9:16 / 1:1 */
  aspectRatio?: string;
  /** Whether to auto-enhance the prompt (optional) */
  enhancePrompt?: boolean;
  /** Random seed (optional) */
  seed?: number;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnFirstFrame?: boolean;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnLastFrame?: boolean;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnFrameAtSecond?: number;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Viral Clone — Motion clone */
export interface ViralCloneMotionRequest {
  /** viral-clone-flash (advanced) / viral-clone-pro (pro) */
  model: string;
  /** Clone type; motion on this page (defaults to script when omitted) */
  cloneMode?: string;
  /** Viral reference video URL, exactly 1 (must be publicly accessible) */
  videoUrls: Array<string>;
  /** Use the reference video length (seconds, rounded up): the result follows the reference video; this is used for billing only. flash ≤15, pro ≤30 */
  duration: number;
  /** 720P (default) / 1080P */
  resolution?: string;
  /** 9:16 / 16:9 / 3:4 / 4:3 / 1:1 / 21:9; pro also accepts adaptive (match the reference video). Omit to auto-pick 9:16 or 16:9 from the reference video */
  aspectRatio?: string;
  /** Extra requirements (optional), e.g. scene, mood, selling points */
  prompt?: string;
  /** Product image URLs (optional, ≤10); omit for non-commerce videos */
  imageUrls?: Array<string>;
  /** Product name (optional) */
  productName?: string;
  /** Selling-point description (optional) */
  productDescription?: string;
  /** Person reference images (optional, ≤10) to set the on-screen person */
  personaImages?: Array<string>;
  /** Model gender: male / female / any */
  personaGender?: string;
  /** Age group: teenager / youth / middle_aged / senior */
  personaAge?: string;
  /** Appearance: caucasian / asian / latino / african / middle_eastern */
  personaEthnicity?: string;
  /** Body type: slim / standard / athletic / chubby */
  personaBodyType?: string;
  /** Outfit reference images (motion clone only, ≤10). With several outfits they are applied in order as the reference video cuts between shots */
  outfitUrls?: Array<string>;
  /** Background / scene reference images (motion clone only, ≤10) */
  backgroundUrls?: Array<string>;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** Viral Clone — Script clone */
export interface ViralCloneScriptRequest {
  /** viral-clone-flash (advanced) / viral-clone-pro (pro) */
  model: string;
  /** Clone type; script on this page (defaults to script when omitted) */
  cloneMode?: string;
  /** Viral reference video URL, exactly 1 (must be publicly accessible) */
  videoUrls: Array<string>;
  /** Product image URLs, 1-10 images */
  imageUrls: Array<string>;
  /** Output length in seconds: flash 2-15, pro 4-30. Also the billed seconds */
  duration: number;
  /** 720P (default) / 1080P */
  resolution?: string;
  /** 9:16 / 16:9 / 3:4 / 4:3 / 1:1 / 21:9; pro also accepts adaptive (match the reference video). Omit to auto-pick 9:16 or 16:9 from the reference video */
  aspectRatio?: string;
  /** Extra requirements (optional), e.g. scene, mood, selling points */
  prompt?: string;
  /** Product name (optional) */
  productName?: string;
  /** Selling-point description (optional) */
  productDescription?: string;
  /** Person reference images (optional, ≤10) to set the on-screen person */
  personaImages?: Array<string>;
  /** Model gender: male / female / any */
  personaGender?: string;
  /** Age group: teenager / youth / middle_aged / senior */
  personaAge?: string;
  /** Appearance: caucasian / asian / latino / african / middle_eastern */
  personaEthnicity?: string;
  /** Body type: slim / standard / athletic / chubby */
  personaBodyType?: string;
  /** Voice-over language (script clone only): zh / en / ja / ko / es / pt / de / fr / it / pl / instrumental (no voice-over) */
  language?: string;
  /** Target market (script clone only), affects localization: north_america / europe / china / japan / korea / sea / brazil */
  market?: string;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** VPro Video — Image / First-Last Frame Video */
export interface VproImageToVideoRequest {
  /** Sub-model: minimax-h3-v / seedance-2.0 / seedance-2.0-fast / seedance-2.5 (see the sub-model table below) */
  model: string;
  /** Video description (optional; materials can drive generation) */
  prompt?: string;
  /** First-frame image URL (publicly reachable); cannot be combined with imageUrls / videoUrls */
  firstFrameUrl: string;
  /** Last-frame image URL (optional; requires firstFrameUrl, produces a first-to-last transition) */
  lastFrameUrl?: string;
  /** Negative prompt (optional) */
  negativePrompt?: string;
  /** Duration (sec), range depends on the sub-model (see table), default 5 */
  duration?: number;
  /** 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled */
  resolution?: string;
  /** Whether to auto-enhance the prompt (optional) */
  enhancePrompt?: boolean;
  /** Random seed (optional) */
  seed?: number;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnFirstFrame?: boolean;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnLastFrame?: boolean;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnFrameAtSecond?: number;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** VPro Video — Reference to Video */
export interface VproReferenceToVideoRequest {
  /** Sub-model: minimax-h3-v / seedance-2.0 / seedance-2.0-fast / seedance-2.5 (see the sub-model table below) */
  model: string;
  /** Video description (optional; materials can drive generation) */
  prompt?: string;
  /** Reference image URL array (≤7, publicly reachable); send at least one of imageUrls / videoUrls */
  imageUrls?: Array<unknown>;
  /** Negative prompt (optional) */
  negativePrompt?: string;
  /** Duration (sec), range depends on the sub-model (see table), default 5 */
  duration?: number;
  /** 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled */
  resolution?: string;
  /** Aspect ratio: 21:9 / 16:9 / 4:3 / 1:1 / 3:4 / 9:16 */
  aspectRatio?: string;
  /** Whether to auto-enhance the prompt (optional) */
  enhancePrompt?: boolean;
  /** Random seed (optional) */
  seed?: number;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnFirstFrame?: boolean;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnLastFrame?: boolean;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnFrameAtSecond?: number;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** VPro Video — Text to Video */
export interface VproTextToVideoRequest {
  /** Sub-model: minimax-h3-v / seedance-2.0 / seedance-2.0-fast / seedance-2.5 (see the sub-model table below) */
  model: string;
  /** Video description (required for text-to-video) */
  prompt: string;
  /** Negative prompt (optional) */
  negativePrompt?: string;
  /** Duration (sec), range depends on the sub-model (see table), default 5 */
  duration?: number;
  /** 540P / 720P / 1080P / 2K / 4K (available tiers depend on the sub-model), default 720P (or the lowest tier if 720P is unavailable); 2K / 4K are upscaled */
  resolution?: string;
  /** Aspect ratio: 21:9 / 16:9 / 4:3 / 1:1 / 3:4 / 9:16 */
  aspectRatio?: string;
  /** Whether to auto-enhance the prompt (optional) */
  enhancePrompt?: boolean;
  /** Random seed (optional) */
  seed?: number;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnFirstFrame?: boolean;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnLastFrame?: boolean;
  /** Also return the first / last / given-second frame image of the result video (optional) */
  returnFrameAtSecond?: number;
  /** Fields not listed here are passed through unchanged. */
  [key: string]: unknown;
}

/** client.image / video / music / asr / ffmpeg / tts */
export interface CapabilityTree {
  music: {
    elevenlabs: {
      /** Generate Sound Effect — `POST /api/octoway/generator/elevenlabs` */
      soundEffect: AsyncCapability<ElevenlabsSoundEffectRequest>;
    };
    lyria: {
      /** Generate Music — `POST /api/octoway/generator/lyria` */
      music: AsyncCapability<LyriaMusicRequest>;
    };
    minimaxMusic: {
      /** Generate Music — `POST /api/octoway/generator/minimax-music` */
      music: AsyncCapability<MinimaxMusicMusicRequest>;
    };
    mureka: {
      /** Generate Music — `POST /api/octoway/generator/mureka` */
      music: AsyncCapability<MurekaMusicRequest>;
    };
    suno: {
      /** Add Instrumental — `POST /api/octoway/generator/suno` */
      addInstrumental: AsyncCapability<SunoAddInstrumentalRequest>;
      /** Add Vocals — `POST /api/octoway/generator/suno` */
      addVocals: AsyncCapability<SunoAddVocalsRequest>;
      /** Adjust Speed — `POST /api/octoway/generator/suno` */
      adjustSpeed: AsyncCapability<SunoAdjustSpeedRequest>;
      /** Crop — `POST /api/octoway/generator/suno` */
      audioCrop: AsyncCapability<SunoAudioCropRequest>;
      /** Fade In / Out — `POST /api/octoway/generator/suno` */
      audioFade: AsyncCapability<SunoAudioFadeRequest>;
      /** Cover — `POST /api/octoway/generator/suno` */
      cover: AsyncCapability<SunoCoverRequest>;
      /** Create New Music — `POST /api/octoway/generator/suno` */
      create: AsyncCapability<SunoCreateRequest>;
      /** Custom Model — `POST /api/octoway/generator/suno` */
      customModel: AsyncCapability<SunoCustomModelRequest>;
      /** Song Download — `POST /api/octoway/v2/suno/download` */
      download: SyncCapability<SunoDownloadRequest>;
      /** Export MP4 / WAV / Timeline / Downbeats — `POST /api/octoway/generator/suno` */
      export: AsyncCapability<SunoExportRequest>;
      /** Extend Song — `POST /api/octoway/generator/suno` */
      extend: AsyncCapability<SunoExtendRequest>;
      /** Get Instrument Stems (MIDI) — `POST /api/octoway/generator/suno` */
      genStemAll: AsyncCapability<SunoGenStemAllRequest>;
      /** Vocal + Instrumental Split — `POST /api/octoway/generator/suno` */
      genStemTwo: AsyncCapability<SunoGenStemTwoRequest>;
      /** Cover Image — `POST /api/octoway/generator/suno` */
      imageGenerate: AsyncCapability<SunoImageGenerateRequest>;
      /** Generate from Inspiration — `POST /api/octoway/generator/suno` */
      inspiration: AsyncCapability<SunoInspirationRequest>;
      /** Generate Lyrics — `POST /api/octoway/generator/suno` */
      lyrics: AsyncCapability<SunoLyricsRequest>;
      /** Mashup Two Songs — `POST /api/octoway/generator/suno` */
      mashup: AsyncCapability<SunoMashupRequest>;
      /** Merge Two Lyrics — `POST /api/octoway/generator/suno` */
      mashupLyrics: AsyncCapability<SunoMashupLyricsRequest>;
      /** MIDI Download — `POST /api/octoway/generator/suno` */
      midi: AsyncCapability<SunoMidiRequest>;
      /** Voice Persona — `POST /api/octoway/generator/suno` */
      persona: AsyncCapability<SunoPersonaRequest>;
      /** Create Inspiration Playlist — `POST /api/octoway/generator/suno` */
      playlistCreate: AsyncCapability<SunoPlaylistCreateRequest>;
      /** Remaster — `POST /api/octoway/generator/suno` */
      remaster: AsyncCapability<SunoRemasterRequest>;
      /** Replace & Auto-merge — `POST /api/octoway/generator/suno` */
      replaceAuto: AsyncCapability<SunoReplaceAutoRequest>;
      /** Merge Clips — `POST /api/octoway/generator/suno` */
      replaceMerge: AsyncCapability<SunoReplaceMergeRequest>;
      /** Replace Section — `POST /api/octoway/generator/suno` */
      replaceSection: AsyncCapability<SunoReplaceSectionRequest>;
      /** Sample — `POST /api/octoway/generator/suno` */
      sample: AsyncCapability<SunoSampleRequest>;
      /** Generate Sound Effect — `POST /api/octoway/generator/suno` */
      sound: AsyncCapability<SunoSoundRequest>;
      /** Upload Audio — `POST /api/octoway/generator/suno` */
      upload: AsyncCapability<SunoUploadRequest>;
      /** Cover Uploaded Audio — `POST /api/octoway/generator/suno` */
      uploadCover: AsyncCapability<SunoUploadCoverRequest>;
      /** Extend Uploaded Audio — `POST /api/octoway/generator/suno` */
      uploadExtend: AsyncCapability<SunoUploadExtendRequest>;
      /** Enhance Tags — `POST /api/octoway/generator/suno` */
      upsampleTags: AsyncCapability<SunoUpsampleTagsRequest>;
      /** Reuse Style with New Lyrics — `POST /api/octoway/generator/suno` */
      useStylesLyrics: AsyncCapability<SunoUseStylesLyricsRequest>;
      /** Standalone Video — `POST /api/octoway/generator/suno` */
      videoStandalone: AsyncCapability<SunoVideoStandaloneRequest>;
      /** Voice Persona ②: Complete — `POST /api/octoway/generator/suno` */
      voicePersonaComplete: AsyncCapability<SunoVoicePersonaCompleteRequest>;
      /** Voice Persona ①: Init — `POST /api/octoway/generator/suno` */
      voicePersonaInit: AsyncCapability<SunoVoicePersonaInitRequest>;
    };
  };
  ffmpeg: {
    /** Burn Subtitle — `POST /v1/ffmpeg/burn_subtitle` */
    burnSubtitle: AsyncCapability<FfmpegBurnSubtitleRequest>;
    /** Compress — `POST /v1/ffmpeg/compress` */
    compress: AsyncCapability<FfmpegCompressRequest>;
    /** Concat — `POST /v1/ffmpeg/concat` */
    concat: AsyncCapability<FfmpegConcatRequest>;
    /** Concat with Transitions — `POST /v1/ffmpeg/concat_transition` */
    concatTransition: AsyncCapability<FfmpegConcatTransitionRequest>;
    /** Extract Audio — `POST /v1/ffmpeg/extract_audio` */
    extractAudio: AsyncCapability<FfmpegExtractAudioRequest>;
    /** Extract Single Frame — `POST /v1/ffmpeg/extract_frame` */
    extractFrame: AsyncCapability<FfmpegExtractFrameRequest>;
    /** Extract Frames — `POST /v1/ffmpeg/frames` */
    frames: AsyncCapability<FfmpegFramesRequest>;
    /** Mux Audio — `POST /v1/ffmpeg/mux` */
    mux: AsyncCapability<FfmpegMuxRequest>;
    /** Timeline Audio Mux — `POST /v1/ffmpeg/mux_timeline` */
    muxTimeline: AsyncCapability<FfmpegMuxTimelineRequest>;
    /** Character Nameplate — `POST /v1/ffmpeg/overlay_text` */
    overlayText: AsyncCapability<FfmpegOverlayTextRequest>;
    /** Media Probe — `POST /v1/ffmpeg/probe` */
    probe: AsyncCapability<FfmpegProbeRequest>;
    /** Deep QC — `POST /v1/ffmpeg/qc` */
    qc: AsyncCapability<FfmpegQcRequest>;
    /** Scale — `POST /v1/ffmpeg/scale` */
    scale: AsyncCapability<FfmpegScaleRequest>;
    /** Thumbnail — `POST /v1/ffmpeg/thumbnail` */
    thumbnail: AsyncCapability<FfmpegThumbnailRequest>;
    /** Video to GIF — `POST /v1/ffmpeg/to_gif` */
    toGif: AsyncCapability<FfmpegToGifRequest>;
    /** Transcode — `POST /v1/ffmpeg/transcode` */
    transcode: AsyncCapability<FfmpegTranscodeRequest>;
    /** Trim — `POST /v1/ffmpeg/trim` */
    trim: AsyncCapability<FfmpegTrimRequest>;
    /** Upload File — `POST /v1/ffmpeg/upload` */
    upload: AsyncCapability<FfmpegUploadRequest>;
    /** Watermark — `POST /v1/ffmpeg/watermark` */
    watermark: AsyncCapability<FfmpegWatermarkRequest>;
  };
  video: {
    grok: {
      /** grok-imagine-video — `POST /api/octoway/generator/grok` */
      grokImagineVideo: AsyncCapability<GrokGrokImagineVideoRequest>;
      /** grok-imagine-video-1.5-preview — `POST /api/octoway/generator/grok` */
      grokImagineVideo15Preview: AsyncCapability<GrokGrokImagineVideo15PreviewRequest>;
      /** grok-video-1.5-max — `POST /api/octoway/generator/grok` */
      grokVideo15Max: AsyncCapability<GrokGrokVideo15MaxRequest>;
      /** grok-video-1.5-pro — `POST /api/octoway/generator/grok` */
      grokVideo15Pro: AsyncCapability<GrokGrokVideo15ProRequest>;
      /** grok-video-3-max — `POST /api/octoway/generator/grok` */
      grokVideo3Max: AsyncCapability<GrokGrokVideo3MaxRequest>;
      /** grok-video-3-pro — `POST /api/octoway/generator/grok` */
      grokVideo3Pro: AsyncCapability<GrokGrokVideo3ProRequest>;
    };
    happywan: {
      /** Image / First-Last Frame Video — `POST /api/octoway/generator/happywan` */
      imageToVideo: AsyncCapability<HappywanImageToVideoRequest>;
      /** Reference to Video — `POST /api/octoway/generator/happywan` */
      referenceToVideo: AsyncCapability<HappywanReferenceToVideoRequest>;
      /** Text to Video — `POST /api/octoway/generator/happywan` */
      textToVideo: AsyncCapability<HappywanTextToVideoRequest>;
    };
    hunyuan: {
      /** Image / First-Last Frame Video — `POST /api/octoway/generator/hunyuan` */
      imageToVideo: AsyncCapability<HunyuanImageToVideoRequest>;
      /** Text to Video — `POST /api/octoway/generator/hunyuan` */
      textToVideo: AsyncCapability<HunyuanTextToVideoRequest>;
    };
    kling: {
      /** Image / First-Last Frame Video — `POST /api/octoway/generator/kling` */
      imageToVideo: AsyncCapability<KlingImageToVideoRequest>;
      /** Reference to Video — `POST /api/octoway/generator/kling` */
      referenceToVideo: AsyncCapability<KlingReferenceToVideoRequest>;
      /** Text to Video — `POST /api/octoway/generator/kling` */
      textToVideo: AsyncCapability<KlingTextToVideoRequest>;
    };
    mingmou: {
      /** Image / First-Last Frame Video — `POST /api/octoway/generator/mingmou` */
      imageToVideo: AsyncCapability<MingmouImageToVideoRequest>;
      /** Text to Video — `POST /api/octoway/generator/mingmou` */
      textToVideo: AsyncCapability<MingmouTextToVideoRequest>;
    };
    minimax: {
      /** CF Super-res — `POST /v1/videos` */
      cf: AsyncCapability<MinimaxCfRequest>;
      /** First/Last Frame Video — `POST /v1/videos` */
      fl2v: AsyncCapability<MinimaxFl2vRequest>;
      /** Flexible Multi-reference — `POST /v1/videos` */
      lhMultiReference: AsyncCapability<MinimaxLhMultiReferenceRequest>;
      /** Multi-image Reference — `POST /v1/videos` */
      multiReference: AsyncCapability<MinimaxMultiReferenceRequest>;
      /** Text to Video — `POST /v1/videos` */
      textToVideo: AsyncCapability<MinimaxTextToVideoRequest>;
    };
    pixverse: {
      /** Image / First-Last Frame Video — `POST /api/octoway/generator/pixverse` */
      imageToVideo: AsyncCapability<PixverseImageToVideoRequest>;
      /** Text to Video — `POST /api/octoway/generator/pixverse` */
      textToVideo: AsyncCapability<PixverseTextToVideoRequest>;
    };
    qwenVideo: {
      /** Image to Video — `POST /api/octoway/generator/qwen` */
      imageToVideo: AsyncCapability<QwenVideoImageToVideoRequest>;
      /** Reference to Video — `POST /api/octoway/generator/qwen` */
      referenceToVideo: AsyncCapability<QwenVideoReferenceToVideoRequest>;
      /** Text to Video — `POST /api/octoway/generator/qwen` */
      textToVideo: AsyncCapability<QwenVideoTextToVideoRequest>;
      /** Video Editing — `POST /api/octoway/generator/qwen` */
      videoEdit: AsyncCapability<QwenVideoVideoEditRequest>;
    };
    seedance2: {
      /** First/Last Frame Video — `POST /api/octoway/generator/seedance2` */
      frames: AsyncCapability<Seedance2FramesRequest>;
      /** Image to Video — `POST /api/octoway/generator/seedance2` */
      imageToVideo: AsyncCapability<Seedance2ImageToVideoRequest>;
      /** Seedance 1.0 (Text / Image) — `POST /api/octoway/generator/seedance2` */
      seedance10: AsyncCapability<Seedance2Seedance10Request>;
      /** Text to Video — `POST /api/octoway/generator/seedance2` */
      textToVideo: AsyncCapability<Seedance2TextToVideoRequest>;
    };
    sora2: {
      /** Image to Video — `POST /api/octoway/generator/sora2` */
      imageToVideo: AsyncCapability<Sora2ImageToVideoRequest>;
      /** Text to Video — `POST /api/octoway/generator/sora2` */
      textToVideo: AsyncCapability<Sora2TextToVideoRequest>;
    };
    veo: {
      /** Text to Video (Fast) — `POST /api/octoway/generator/veo` */
      fast: AsyncCapability<VeoFastRequest>;
      /** First/Last Frame Video — `POST /api/octoway/generator/veo` */
      frames: AsyncCapability<VeoFramesRequest>;
      /** Image to Video — `POST /api/octoway/generator/veo` */
      imageToVideo: AsyncCapability<VeoImageToVideoRequest>;
      /** Text to Video (Standard) — `POST /api/octoway/generator/veo` */
      textToVideo: AsyncCapability<VeoTextToVideoRequest>;
    };
    vidu: {
      /** Image / First-Last Frame Video — `POST /api/octoway/generator/vidu` */
      imageToVideo: AsyncCapability<ViduImageToVideoRequest>;
      /** Reference to Video — `POST /api/octoway/generator/vidu` */
      referenceToVideo: AsyncCapability<ViduReferenceToVideoRequest>;
      /** Text to Video — `POST /api/octoway/generator/vidu` */
      textToVideo: AsyncCapability<ViduTextToVideoRequest>;
    };
    viralClone: {
      /** Motion clone — `POST /api/octoway/generator/viralclone` */
      motion: AsyncCapability<ViralCloneMotionRequest>;
      /** Script clone — `POST /api/octoway/generator/viralclone` */
      script: AsyncCapability<ViralCloneScriptRequest>;
    };
    vpro: {
      /** Image / First-Last Frame Video — `POST /api/octoway/generator/vpro` */
      imageToVideo: AsyncCapability<VproImageToVideoRequest>;
      /** Reference to Video — `POST /api/octoway/generator/vpro` */
      referenceToVideo: AsyncCapability<VproReferenceToVideoRequest>;
      /** Text to Video — `POST /api/octoway/generator/vpro` */
      textToVideo: AsyncCapability<VproTextToVideoRequest>;
    };
  };
  image: {
    hunyuanImage: {
      /** 3D Model Generation — `POST /api/octoway/generator/hunyuan` */
      _3d: AsyncCapability<HunyuanImage3dRequest>;
      /** Reference to Image — `POST /api/octoway/generator/hunyuan` */
      imageToImage: AsyncCapability<HunyuanImageImageToImageRequest>;
      /** Panorama — `POST /api/octoway/generator/hunyuan` */
      panorama: AsyncCapability<HunyuanImagePanoramaRequest>;
      /** Text to Image — `POST /api/octoway/generator/hunyuan` */
      textToImage: AsyncCapability<HunyuanImageTextToImageRequest>;
    };
    klingImage: {
      /** Reference to Image — `POST /api/octoway/generator/kling` */
      imageToImage: AsyncCapability<KlingImageImageToImageRequest>;
      /** Text to Image — `POST /api/octoway/generator/kling` */
      textToImage: AsyncCapability<KlingImageTextToImageRequest>;
    };
    mingmouImage: {
      /** Text to Image — `POST /api/octoway/generator/mingmou` */
      textToImage: AsyncCapability<MingmouImageTextToImageRequest>;
    };
    mj: {
      /** Text to Image — `POST /api/octoway/generator/mj` */
      textToImage: AsyncCapability<MjTextToImageRequest>;
    };
    nano: {
      /** Image to Image — `POST /api/octoway/generator/nano` */
      imageToImage: AsyncCapability<NanoImageToImageRequest>;
      /** Synchronous call (Gemini protocol) — `POST /v1beta/models/{model}:generateContent` */
      syncCall: SyncCapability<NanoSyncCallRequest>;
      /** multipart form upload (text-to-image / image-to-image) — `POST /v1beta/models/{model}:generateContent` */
      syncCallMultipart: SyncCapability<NanoSyncCallMultipartRequest>;
      /** Text to Image — `POST /api/octoway/generator/nano` */
      textToImage: AsyncCapability<NanoTextToImageRequest>;
    };
    qwen: {
      /** Image Editing — `POST /api/octoway/generator/qwen` */
      imageEdit: AsyncCapability<QwenImageEditRequest>;
      /** Text to Image — `POST /api/octoway/generator/qwen` */
      textToImage: AsyncCapability<QwenTextToImageRequest>;
    };
    seedream: {
      /** Reference to Image — `POST /api/octoway/generator/seedream` */
      imageToImage: AsyncCapability<SeedreamImageToImageRequest>;
      /** Text to Image — `POST /api/octoway/generator/seedream` */
      textToImage: AsyncCapability<SeedreamTextToImageRequest>;
    };
    gptImage: {
      /** Image to Image — `POST /api/octoway/generator/gpt-image` */
      imageToImage: AsyncCapability<SoraImageToImageRequest>;
      /** Synchronous call (GPT-Image) — `POST /v1/images/generations` */
      syncCall: SyncCapability<SoraSyncCallRequest>;
      /** Image-to-image (edits) — `POST /v1/images/edits` */
      syncCallEdits: SyncCapability<SoraSyncCallEditsRequest>;
      /** Image variations — `POST /v1/images/variations` */
      syncCallVariations: SyncCapability<SoraSyncCallVariationsRequest>;
      /** Text to Image — `POST /api/octoway/generator/gpt-image` */
      textToImage: AsyncCapability<SoraTextToImageRequest>;
    };
    viduImage: {
      /** Reference to Image — `POST /api/octoway/generator/vidu` */
      imageToImage: AsyncCapability<ViduImageImageToImageRequest>;
      /** Text to Image — `POST /api/octoway/generator/vidu` */
      textToImage: AsyncCapability<ViduImageTextToImageRequest>;
    };
  };
  asr: {
    qwenAsr: {
      /** Fast Recognition (Text) — `POST /api/octoway/generator/qwen` */
      fastRecognition: AsyncCapability<QwenAsrFastRecognitionRequest>;
      /** File Transcription — `POST /api/octoway/generator/qwen` */
      fileTranscription: AsyncCapability<QwenAsrFileTranscriptionRequest>;
    };
  };
  tts: {
    /** Text to speech — `POST /v1/tts` */
    synthesize: SyncCapability<TtsSynthesizeRequest>;
  };
}

export function buildCapabilities(http: HttpClient): CapabilityTree {
  const async = <R>(d: Descriptor) => new AsyncCapability<R>(http, d);
  const sync = <R>(d: Descriptor) => new SyncCapability<R>(http, d);
  return {
    music: {
      elevenlabs: {
        soundEffect: async({"id":"elevenlabs/sound-effect","mode":"async","method":"POST","path":"/api/octoway/generator/elevenlabs","queryPath":"/api/octoway/info/elevenlabs?id={id}","contentType":"application/json"}),
      },
      lyria: {
        music: async({"id":"lyria/music","mode":"async","method":"POST","path":"/api/octoway/generator/lyria","queryPath":"/api/octoway/info/lyria?id={id}","contentType":"application/json"}),
      },
      minimaxMusic: {
        music: async({"id":"minimax-music/music","mode":"async","method":"POST","path":"/api/octoway/generator/minimax-music","queryPath":"/api/octoway/info/minimax-music?id={id}","contentType":"application/json"}),
      },
      mureka: {
        music: async({"id":"mureka/music","mode":"async","method":"POST","path":"/api/octoway/generator/mureka","queryPath":"/api/octoway/info/mureka?id={id}","contentType":"application/json"}),
      },
      suno: {
        addInstrumental: async({"id":"suno/add-instrumental","mode":"async","method":"POST","path":"/api/octoway/generator/suno","queryPath":"/api/octoway/info/suno?id={id}","contentType":"application/json","task":"add_instrumental"}),
        addVocals: async({"id":"suno/add-vocals","mode":"async","method":"POST","path":"/api/octoway/generator/suno","queryPath":"/api/octoway/info/suno?id={id}","contentType":"application/json","task":"add_vocals"}),
        adjustSpeed: async({"id":"suno/adjust-speed","mode":"async","method":"POST","path":"/api/octoway/generator/suno","queryPath":"/api/octoway/info/suno?id={id}","contentType":"application/json","task":"adjustSpeed"}),
        audioCrop: async({"id":"suno/audio-crop","mode":"async","method":"POST","path":"/api/octoway/generator/suno","queryPath":"/api/octoway/info/suno?id={id}","contentType":"application/json","task":"audioCrop"}),
        audioFade: async({"id":"suno/audio-fade","mode":"async","method":"POST","path":"/api/octoway/generator/suno","queryPath":"/api/octoway/info/suno?id={id}","contentType":"application/json","task":"audioFade"}),
        cover: async({"id":"suno/cover","mode":"async","method":"POST","path":"/api/octoway/generator/suno","queryPath":"/api/octoway/info/suno?id={id}","contentType":"application/json","task":"cover"}),
        create: async({"id":"suno/create","mode":"async","method":"POST","path":"/api/octoway/generator/suno","queryPath":"/api/octoway/info/suno?id={id}","contentType":"application/json","task":"create"}),
        customModel: async({"id":"suno/custom-model","mode":"async","method":"POST","path":"/api/octoway/generator/suno","queryPath":"/api/octoway/info/suno?id={id}","contentType":"application/json","task":"customModel"}),
        download: sync({"id":"suno/download","mode":"sync","method":"POST","path":"/api/octoway/v2/suno/download","contentType":"application/json","task":"download"}),
        export: async({"id":"suno/export","mode":"async","method":"POST","path":"/api/octoway/generator/suno","queryPath":"/api/octoway/info/suno?id={id}","contentType":"application/json","task":"mp4"}),
        extend: async({"id":"suno/extend","mode":"async","method":"POST","path":"/api/octoway/generator/suno","queryPath":"/api/octoway/info/suno?id={id}","contentType":"application/json","task":"extend"}),
        genStemAll: async({"id":"suno/gen-stem-all","mode":"async","method":"POST","path":"/api/octoway/generator/suno","queryPath":"/api/octoway/info/suno?id={id}","contentType":"application/json","task":"gen_stem_all"}),
        genStemTwo: async({"id":"suno/gen-stem-two","mode":"async","method":"POST","path":"/api/octoway/generator/suno","queryPath":"/api/octoway/info/suno?id={id}","contentType":"application/json","task":"gen_stem_two"}),
        imageGenerate: async({"id":"suno/image-generate","mode":"async","method":"POST","path":"/api/octoway/generator/suno","queryPath":"/api/octoway/info/suno?id={id}","contentType":"application/json","task":"imageGenerate"}),
        inspiration: async({"id":"suno/inspiration","mode":"async","method":"POST","path":"/api/octoway/generator/suno","queryPath":"/api/octoway/info/suno?id={id}","contentType":"application/json","task":"inspiration"}),
        lyrics: async({"id":"suno/lyrics","mode":"async","method":"POST","path":"/api/octoway/generator/suno","queryPath":"/api/octoway/info/suno?id={id}","contentType":"application/json","task":"lyrics"}),
        mashup: async({"id":"suno/mashup","mode":"async","method":"POST","path":"/api/octoway/generator/suno","queryPath":"/api/octoway/info/suno?id={id}","contentType":"application/json","task":"mashup"}),
        mashupLyrics: async({"id":"suno/mashup-lyrics","mode":"async","method":"POST","path":"/api/octoway/generator/suno","queryPath":"/api/octoway/info/suno?id={id}","contentType":"application/json","task":"mashupLyrics"}),
        midi: async({"id":"suno/midi","mode":"async","method":"POST","path":"/api/octoway/generator/suno","queryPath":"/api/octoway/info/suno?id={id}","contentType":"application/json","task":"mdi"}),
        persona: async({"id":"suno/persona","mode":"async","method":"POST","path":"/api/octoway/generator/suno","queryPath":"/api/octoway/info/suno?id={id}","contentType":"application/json","task":"persona"}),
        playlistCreate: async({"id":"suno/playlist-create","mode":"async","method":"POST","path":"/api/octoway/generator/suno","queryPath":"/api/octoway/info/suno?id={id}","contentType":"application/json","task":"playlist_create"}),
        remaster: async({"id":"suno/remaster","mode":"async","method":"POST","path":"/api/octoway/generator/suno","queryPath":"/api/octoway/info/suno?id={id}","contentType":"application/json","task":"remaster"}),
        replaceAuto: async({"id":"suno/replace-auto","mode":"async","method":"POST","path":"/api/octoway/generator/suno","queryPath":"/api/octoway/info/suno?id={id}","contentType":"application/json","task":"replace_auto"}),
        replaceMerge: async({"id":"suno/replace-merge","mode":"async","method":"POST","path":"/api/octoway/generator/suno","queryPath":"/api/octoway/info/suno?id={id}","contentType":"application/json","task":"replace_merge"}),
        replaceSection: async({"id":"suno/replace-section","mode":"async","method":"POST","path":"/api/octoway/generator/suno","queryPath":"/api/octoway/info/suno?id={id}","contentType":"application/json","task":"replace_section"}),
        sample: async({"id":"suno/sample","mode":"async","method":"POST","path":"/api/octoway/generator/suno","queryPath":"/api/octoway/info/suno?id={id}","contentType":"application/json","task":"sample"}),
        sound: async({"id":"suno/sound","mode":"async","method":"POST","path":"/api/octoway/generator/suno","queryPath":"/api/octoway/info/suno?id={id}","contentType":"application/json","task":"sound"}),
        upload: async({"id":"suno/upload","mode":"async","method":"POST","path":"/api/octoway/generator/suno","queryPath":"/api/octoway/info/suno?id={id}","contentType":"application/json","task":"upload"}),
        uploadCover: async({"id":"suno/upload-cover","mode":"async","method":"POST","path":"/api/octoway/generator/suno","queryPath":"/api/octoway/info/suno?id={id}","contentType":"application/json","task":"upload_cover"}),
        uploadExtend: async({"id":"suno/upload-extend","mode":"async","method":"POST","path":"/api/octoway/generator/suno","queryPath":"/api/octoway/info/suno?id={id}","contentType":"application/json","task":"upload_extend"}),
        upsampleTags: async({"id":"suno/upsample-tags","mode":"async","method":"POST","path":"/api/octoway/generator/suno","queryPath":"/api/octoway/info/suno?id={id}","contentType":"application/json","task":"upsample_tags"}),
        useStylesLyrics: async({"id":"suno/use-styles-lyrics","mode":"async","method":"POST","path":"/api/octoway/generator/suno","queryPath":"/api/octoway/info/suno?id={id}","contentType":"application/json","task":"use_styles_lyrics"}),
        videoStandalone: async({"id":"suno/video-standalone","mode":"async","method":"POST","path":"/api/octoway/generator/suno","queryPath":"/api/octoway/info/suno?id={id}","contentType":"application/json","task":"videoStandaloneGenerate"}),
        voicePersonaComplete: async({"id":"suno/voice-persona-complete","mode":"async","method":"POST","path":"/api/octoway/generator/suno","queryPath":"/api/octoway/info/suno?id={id}","contentType":"application/json","task":"voicePersona_complete"}),
        voicePersonaInit: async({"id":"suno/voice-persona-init","mode":"async","method":"POST","path":"/api/octoway/generator/suno","queryPath":"/api/octoway/info/suno?id={id}","contentType":"application/json","task":"voicePersona_init"}),
      },
    },
    ffmpeg: {
      burnSubtitle: async({"id":"ffmpeg/burn_subtitle","mode":"async","method":"POST","path":"/v1/ffmpeg/burn_subtitle","queryPath":"/v1/ffmpeg/info?id={id}","contentType":"application/json"}),
      compress: async({"id":"ffmpeg/compress","mode":"async","method":"POST","path":"/v1/ffmpeg/compress","queryPath":"/v1/ffmpeg/info?id={id}","contentType":"application/json"}),
      concat: async({"id":"ffmpeg/concat","mode":"async","method":"POST","path":"/v1/ffmpeg/concat","queryPath":"/v1/ffmpeg/info?id={id}","contentType":"application/json"}),
      concatTransition: async({"id":"ffmpeg/concat_transition","mode":"async","method":"POST","path":"/v1/ffmpeg/concat_transition","queryPath":"/v1/ffmpeg/info?id={id}","contentType":"application/json"}),
      extractAudio: async({"id":"ffmpeg/extract_audio","mode":"async","method":"POST","path":"/v1/ffmpeg/extract_audio","queryPath":"/v1/ffmpeg/info?id={id}","contentType":"application/json"}),
      extractFrame: async({"id":"ffmpeg/extract_frame","mode":"async","method":"POST","path":"/v1/ffmpeg/extract_frame","queryPath":"/v1/ffmpeg/info?id={id}","contentType":"application/json"}),
      frames: async({"id":"ffmpeg/frames","mode":"async","method":"POST","path":"/v1/ffmpeg/frames","queryPath":"/v1/ffmpeg/info?id={id}","contentType":"application/json"}),
      mux: async({"id":"ffmpeg/mux","mode":"async","method":"POST","path":"/v1/ffmpeg/mux","queryPath":"/v1/ffmpeg/info?id={id}","contentType":"application/json"}),
      muxTimeline: async({"id":"ffmpeg/mux_timeline","mode":"async","method":"POST","path":"/v1/ffmpeg/mux_timeline","queryPath":"/v1/ffmpeg/info?id={id}","contentType":"application/json"}),
      overlayText: async({"id":"ffmpeg/overlay_text","mode":"async","method":"POST","path":"/v1/ffmpeg/overlay_text","queryPath":"/v1/ffmpeg/info?id={id}","contentType":"application/json"}),
      probe: async({"id":"ffmpeg/probe","mode":"async","method":"POST","path":"/v1/ffmpeg/probe","queryPath":"/v1/ffmpeg/info?id={id}","contentType":"application/json"}),
      qc: async({"id":"ffmpeg/qc","mode":"async","method":"POST","path":"/v1/ffmpeg/qc","queryPath":"/v1/ffmpeg/info?id={id}","contentType":"application/json"}),
      scale: async({"id":"ffmpeg/scale","mode":"async","method":"POST","path":"/v1/ffmpeg/scale","queryPath":"/v1/ffmpeg/info?id={id}","contentType":"application/json"}),
      thumbnail: async({"id":"ffmpeg/thumbnail","mode":"async","method":"POST","path":"/v1/ffmpeg/thumbnail","queryPath":"/v1/ffmpeg/info?id={id}","contentType":"application/json"}),
      toGif: async({"id":"ffmpeg/to_gif","mode":"async","method":"POST","path":"/v1/ffmpeg/to_gif","queryPath":"/v1/ffmpeg/info?id={id}","contentType":"application/json"}),
      transcode: async({"id":"ffmpeg/transcode","mode":"async","method":"POST","path":"/v1/ffmpeg/transcode","queryPath":"/v1/ffmpeg/info?id={id}","contentType":"application/json"}),
      trim: async({"id":"ffmpeg/trim","mode":"async","method":"POST","path":"/v1/ffmpeg/trim","queryPath":"/v1/ffmpeg/info?id={id}","contentType":"application/json"}),
      upload: async({"id":"ffmpeg/upload","mode":"async","method":"POST","path":"/v1/ffmpeg/upload","queryPath":"/v1/ffmpeg/info?id={id}","contentType":"multipart/form-data"}),
      watermark: async({"id":"ffmpeg/watermark","mode":"async","method":"POST","path":"/v1/ffmpeg/watermark","queryPath":"/v1/ffmpeg/info?id={id}","contentType":"application/json"}),
    },
    video: {
      grok: {
        grokImagineVideo: async({"id":"grok/grok-imagine-video","mode":"async","method":"POST","path":"/api/octoway/generator/grok","queryPath":"/api/octoway/info/grok?id={id}","contentType":"application/json"}),
        grokImagineVideo15Preview: async({"id":"grok/grok-imagine-video-1.5-preview","mode":"async","method":"POST","path":"/api/octoway/generator/grok","queryPath":"/api/octoway/info/grok?id={id}","contentType":"application/json"}),
        grokVideo15Max: async({"id":"grok/grok-video-1.5-max","mode":"async","method":"POST","path":"/api/octoway/generator/grok","queryPath":"/api/octoway/info/grok?id={id}","contentType":"application/json"}),
        grokVideo15Pro: async({"id":"grok/grok-video-1.5-pro","mode":"async","method":"POST","path":"/api/octoway/generator/grok","queryPath":"/api/octoway/info/grok?id={id}","contentType":"application/json"}),
        grokVideo3Max: async({"id":"grok/grok-video-3-max","mode":"async","method":"POST","path":"/api/octoway/generator/grok","queryPath":"/api/octoway/info/grok?id={id}","contentType":"application/json"}),
        grokVideo3Pro: async({"id":"grok/grok-video-3-pro","mode":"async","method":"POST","path":"/api/octoway/generator/grok","queryPath":"/api/octoway/info/grok?id={id}","contentType":"application/json"}),
      },
      happywan: {
        imageToVideo: async({"id":"happywan/image-to-video","mode":"async","method":"POST","path":"/api/octoway/generator/happywan","queryPath":"/api/octoway/info/happywan?id={id}","contentType":"application/json"}),
        referenceToVideo: async({"id":"happywan/reference-to-video","mode":"async","method":"POST","path":"/api/octoway/generator/happywan","queryPath":"/api/octoway/info/happywan?id={id}","contentType":"application/json"}),
        textToVideo: async({"id":"happywan/text-to-video","mode":"async","method":"POST","path":"/api/octoway/generator/happywan","queryPath":"/api/octoway/info/happywan?id={id}","contentType":"application/json"}),
      },
      hunyuan: {
        imageToVideo: async({"id":"hunyuan/image-to-video","mode":"async","method":"POST","path":"/api/octoway/generator/hunyuan","queryPath":"/api/octoway/info/hunyuan?id={id}","contentType":"application/json"}),
        textToVideo: async({"id":"hunyuan/text-to-video","mode":"async","method":"POST","path":"/api/octoway/generator/hunyuan","queryPath":"/api/octoway/info/hunyuan?id={id}","contentType":"application/json"}),
      },
      kling: {
        imageToVideo: async({"id":"kling/image-to-video","mode":"async","method":"POST","path":"/api/octoway/generator/kling","queryPath":"/api/octoway/info/kling?id={id}","contentType":"application/json"}),
        referenceToVideo: async({"id":"kling/reference-to-video","mode":"async","method":"POST","path":"/api/octoway/generator/kling","queryPath":"/api/octoway/info/kling?id={id}","contentType":"application/json"}),
        textToVideo: async({"id":"kling/text-to-video","mode":"async","method":"POST","path":"/api/octoway/generator/kling","queryPath":"/api/octoway/info/kling?id={id}","contentType":"application/json"}),
      },
      mingmou: {
        imageToVideo: async({"id":"mingmou/image-to-video","mode":"async","method":"POST","path":"/api/octoway/generator/mingmou","queryPath":"/api/octoway/info/mingmou?id={id}","contentType":"application/json"}),
        textToVideo: async({"id":"mingmou/text-to-video","mode":"async","method":"POST","path":"/api/octoway/generator/mingmou","queryPath":"/api/octoway/info/mingmou?id={id}","contentType":"application/json"}),
      },
      minimax: {
        cf: async({"id":"minimax/cf","mode":"raw-async","method":"POST","path":"/v1/videos","queryPath":"/v1/videos/{id}","contentType":"application/json"}),
        fl2v: async({"id":"minimax/fl2v","mode":"raw-async","method":"POST","path":"/v1/videos","queryPath":"/v1/videos/{id}","contentType":"application/json"}),
        lhMultiReference: async({"id":"minimax/lh-multi-reference","mode":"raw-async","method":"POST","path":"/v1/videos","queryPath":"/v1/videos/{id}","contentType":"application/json"}),
        multiReference: async({"id":"minimax/multi-reference","mode":"raw-async","method":"POST","path":"/v1/videos","queryPath":"/v1/videos/{id}","contentType":"application/json"}),
        textToVideo: async({"id":"minimax/text-to-video","mode":"raw-async","method":"POST","path":"/v1/videos","queryPath":"/v1/videos/{id}","contentType":"application/json"}),
      },
      pixverse: {
        imageToVideo: async({"id":"pixverse/image-to-video","mode":"async","method":"POST","path":"/api/octoway/generator/pixverse","queryPath":"/api/octoway/info/pixverse?id={id}","contentType":"application/json"}),
        textToVideo: async({"id":"pixverse/text-to-video","mode":"async","method":"POST","path":"/api/octoway/generator/pixverse","queryPath":"/api/octoway/info/pixverse?id={id}","contentType":"application/json"}),
      },
      qwenVideo: {
        imageToVideo: async({"id":"qwen-video/image-to-video","mode":"async","method":"POST","path":"/api/octoway/generator/qwen","queryPath":"/api/octoway/info/qwen?id={id}","contentType":"application/json"}),
        referenceToVideo: async({"id":"qwen-video/reference-to-video","mode":"async","method":"POST","path":"/api/octoway/generator/qwen","queryPath":"/api/octoway/info/qwen?id={id}","contentType":"application/json"}),
        textToVideo: async({"id":"qwen-video/text-to-video","mode":"async","method":"POST","path":"/api/octoway/generator/qwen","queryPath":"/api/octoway/info/qwen?id={id}","contentType":"application/json"}),
        videoEdit: async({"id":"qwen-video/video-edit","mode":"async","method":"POST","path":"/api/octoway/generator/qwen","queryPath":"/api/octoway/info/qwen?id={id}","contentType":"application/json"}),
      },
      seedance2: {
        frames: async({"id":"seedance2/frames","mode":"async","method":"POST","path":"/api/octoway/generator/seedance2","queryPath":"/api/octoway/info/seedance2?id={id}","contentType":"application/json"}),
        imageToVideo: async({"id":"seedance2/image-to-video","mode":"async","method":"POST","path":"/api/octoway/generator/seedance2","queryPath":"/api/octoway/info/seedance2?id={id}","contentType":"application/json"}),
        seedance10: async({"id":"seedance2/seedance-1.0","mode":"async","method":"POST","path":"/api/octoway/generator/seedance2","queryPath":"/api/octoway/info/seedance2?id={id}","contentType":"application/json"}),
        textToVideo: async({"id":"seedance2/text-to-video","mode":"async","method":"POST","path":"/api/octoway/generator/seedance2","queryPath":"/api/octoway/info/seedance2?id={id}","contentType":"application/json"}),
      },
      sora2: {
        imageToVideo: async({"id":"sora2/image-to-video","mode":"async","method":"POST","path":"/api/octoway/generator/sora2","queryPath":"/api/octoway/info/sora2?id={id}","contentType":"application/json"}),
        textToVideo: async({"id":"sora2/text-to-video","mode":"async","method":"POST","path":"/api/octoway/generator/sora2","queryPath":"/api/octoway/info/sora2?id={id}","contentType":"application/json"}),
      },
      veo: {
        fast: async({"id":"veo/fast","mode":"async","method":"POST","path":"/api/octoway/generator/veo","queryPath":"/api/octoway/info/veo?id={id}","contentType":"application/json"}),
        frames: async({"id":"veo/frames","mode":"async","method":"POST","path":"/api/octoway/generator/veo","queryPath":"/api/octoway/info/veo?id={id}","contentType":"application/json"}),
        imageToVideo: async({"id":"veo/image-to-video","mode":"async","method":"POST","path":"/api/octoway/generator/veo","queryPath":"/api/octoway/info/veo?id={id}","contentType":"application/json"}),
        textToVideo: async({"id":"veo/text-to-video","mode":"async","method":"POST","path":"/api/octoway/generator/veo","queryPath":"/api/octoway/info/veo?id={id}","contentType":"application/json"}),
      },
      vidu: {
        imageToVideo: async({"id":"vidu/image-to-video","mode":"async","method":"POST","path":"/api/octoway/generator/vidu","queryPath":"/api/octoway/info/vidu?id={id}","contentType":"application/json"}),
        referenceToVideo: async({"id":"vidu/reference-to-video","mode":"async","method":"POST","path":"/api/octoway/generator/vidu","queryPath":"/api/octoway/info/vidu?id={id}","contentType":"application/json"}),
        textToVideo: async({"id":"vidu/text-to-video","mode":"async","method":"POST","path":"/api/octoway/generator/vidu","queryPath":"/api/octoway/info/vidu?id={id}","contentType":"application/json"}),
      },
      viralClone: {
        motion: async({"id":"viral-clone/motion","mode":"async","method":"POST","path":"/api/octoway/generator/viralclone","queryPath":"/api/octoway/info/viralclone?id={id}","contentType":"application/json"}),
        script: async({"id":"viral-clone/script","mode":"async","method":"POST","path":"/api/octoway/generator/viralclone","queryPath":"/api/octoway/info/viralclone?id={id}","contentType":"application/json"}),
      },
      vpro: {
        imageToVideo: async({"id":"vpro/image-to-video","mode":"async","method":"POST","path":"/api/octoway/generator/vpro","queryPath":"/api/octoway/info/vpro?id={id}","contentType":"application/json"}),
        referenceToVideo: async({"id":"vpro/reference-to-video","mode":"async","method":"POST","path":"/api/octoway/generator/vpro","queryPath":"/api/octoway/info/vpro?id={id}","contentType":"application/json"}),
        textToVideo: async({"id":"vpro/text-to-video","mode":"async","method":"POST","path":"/api/octoway/generator/vpro","queryPath":"/api/octoway/info/vpro?id={id}","contentType":"application/json"}),
      },
    },
    image: {
      hunyuanImage: {
        _3d: async({"id":"hunyuan-image/3d","mode":"async","method":"POST","path":"/api/octoway/generator/hunyuan","queryPath":"/api/octoway/info/hunyuan?id={id}","contentType":"application/json"}),
        imageToImage: async({"id":"hunyuan-image/image-to-image","mode":"async","method":"POST","path":"/api/octoway/generator/hunyuan","queryPath":"/api/octoway/info/hunyuan?id={id}","contentType":"application/json"}),
        panorama: async({"id":"hunyuan-image/panorama","mode":"async","method":"POST","path":"/api/octoway/generator/hunyuan","queryPath":"/api/octoway/info/hunyuan?id={id}","contentType":"application/json"}),
        textToImage: async({"id":"hunyuan-image/text-to-image","mode":"async","method":"POST","path":"/api/octoway/generator/hunyuan","queryPath":"/api/octoway/info/hunyuan?id={id}","contentType":"application/json"}),
      },
      klingImage: {
        imageToImage: async({"id":"kling-image/image-to-image","mode":"async","method":"POST","path":"/api/octoway/generator/kling","queryPath":"/api/octoway/info/kling?id={id}","contentType":"application/json"}),
        textToImage: async({"id":"kling-image/text-to-image","mode":"async","method":"POST","path":"/api/octoway/generator/kling","queryPath":"/api/octoway/info/kling?id={id}","contentType":"application/json"}),
      },
      mingmouImage: {
        textToImage: async({"id":"mingmou-image/text-to-image","mode":"async","method":"POST","path":"/api/octoway/generator/mingmou","queryPath":"/api/octoway/info/mingmou?id={id}","contentType":"application/json"}),
      },
      mj: {
        textToImage: async({"id":"mj/text-to-image","mode":"async","method":"POST","path":"/api/octoway/generator/mj","queryPath":"/api/octoway/info/mj?id={id}","contentType":"application/json"}),
      },
      nano: {
        imageToImage: async({"id":"nano/image-to-image","mode":"async","method":"POST","path":"/api/octoway/generator/nano","queryPath":"/api/octoway/info/nano?id={id}","contentType":"application/json"}),
        syncCall: sync({"id":"nano/sync-call","mode":"sync","method":"POST","path":"/v1beta/models/{model}:generateContent","contentType":"application/json","pathVars":["model"]}),
        syncCallMultipart: sync({"id":"nano/sync-call#multipart","mode":"sync","method":"POST","path":"/v1beta/models/{model}:generateContent","contentType":"multipart/form-data","pathVars":["model"]}),
        textToImage: async({"id":"nano/text-to-image","mode":"async","method":"POST","path":"/api/octoway/generator/nano","queryPath":"/api/octoway/info/nano?id={id}","contentType":"application/json"}),
      },
      qwen: {
        imageEdit: async({"id":"qwen/image-edit","mode":"async","method":"POST","path":"/api/octoway/generator/qwen","queryPath":"/api/octoway/info/qwen?id={id}","contentType":"application/json"}),
        textToImage: async({"id":"qwen/text-to-image","mode":"async","method":"POST","path":"/api/octoway/generator/qwen","queryPath":"/api/octoway/info/qwen?id={id}","contentType":"application/json"}),
      },
      seedream: {
        imageToImage: async({"id":"seedream/image-to-image","mode":"async","method":"POST","path":"/api/octoway/generator/seedream","queryPath":"/api/octoway/info/seedream?id={id}","contentType":"application/json"}),
        textToImage: async({"id":"seedream/text-to-image","mode":"async","method":"POST","path":"/api/octoway/generator/seedream","queryPath":"/api/octoway/info/seedream?id={id}","contentType":"application/json"}),
      },
      gptImage: {
        imageToImage: async({"id":"sora/image-to-image","mode":"async","method":"POST","path":"/api/octoway/generator/gpt-image","queryPath":"/api/octoway/info/gpt-image?id={id}","contentType":"application/json"}),
        syncCall: sync({"id":"sora/sync-call","mode":"sync","method":"POST","path":"/v1/images/generations","contentType":"application/json"}),
        syncCallEdits: sync({"id":"sora/sync-call#edits","mode":"sync","method":"POST","path":"/v1/images/edits","contentType":"multipart/form-data","formNames":{"image":"image[]"}}),
        syncCallVariations: sync({"id":"sora/sync-call#variations","mode":"sync","method":"POST","path":"/v1/images/variations","contentType":"multipart/form-data","formNames":{"image":"image[]"}}),
        textToImage: async({"id":"sora/text-to-image","mode":"async","method":"POST","path":"/api/octoway/generator/gpt-image","queryPath":"/api/octoway/info/gpt-image?id={id}","contentType":"application/json"}),
      },
      viduImage: {
        imageToImage: async({"id":"vidu-image/image-to-image","mode":"async","method":"POST","path":"/api/octoway/generator/vidu","queryPath":"/api/octoway/info/vidu?id={id}","contentType":"application/json"}),
        textToImage: async({"id":"vidu-image/text-to-image","mode":"async","method":"POST","path":"/api/octoway/generator/vidu","queryPath":"/api/octoway/info/vidu?id={id}","contentType":"application/json"}),
      },
    },
    asr: {
      qwenAsr: {
        fastRecognition: async({"id":"qwen-asr/fast-recognition","mode":"async","method":"POST","path":"/api/octoway/generator/qwen","queryPath":"/api/octoway/info/qwen?id={id}","contentType":"application/json"}),
        fileTranscription: async({"id":"qwen-asr/file-transcription","mode":"async","method":"POST","path":"/api/octoway/generator/qwen","queryPath":"/api/octoway/info/qwen?id={id}","contentType":"application/json"}),
      },
    },
    tts: {
      synthesize: sync({"id":"tts/synthesize","mode":"sync","method":"POST","path":"/v1/tts","contentType":"application/json"}),
    },
  } as unknown as CapabilityTree;
}
