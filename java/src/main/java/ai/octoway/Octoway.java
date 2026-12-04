package ai.octoway;

import ai.octoway.api.AsrApi;
import ai.octoway.api.FfmpegApi;
import ai.octoway.api.ImageApi;
import ai.octoway.api.MusicApi;
import ai.octoway.api.TtsApi;
import ai.octoway.api.VideoApi;
import ai.octoway.internal.HttpCore;
import java.time.Duration;
import java.util.LinkedHashMap;
import java.util.Map;
import okhttp3.OkHttpClient;

/**
 * The Octoway client. Create one and reuse it; it is thread-safe.
 *
 * <pre>{@code
 * try (Octoway client = Octoway.create()) {   // reads OCTOWAY_API_KEY
 *     JsonNode reply = client.chat().completions().create(Params.of(
 *         "model", "gpt-5",
 *         "messages", Arrays.asList(Params.of("role", "user", "content", "Hello"))));
 * }
 * }</pre>
 */
public final class Octoway implements AutoCloseable {
    private final OkHttpClient ownedClient;
    private final Chat chat;
    private final Messages messages;
    private final Responses responses;
    private final Models models;
    private final Tasks tasks;
    private final ImageApi image;
    private final VideoApi video;
    private final MusicApi music;
    private final AsrApi asr;
    private final FfmpegApi ffmpeg;
    private final TtsApi tts;

    private Octoway(Builder b) {
        String key = b.apiKey != null ? b.apiKey : System.getenv("OCTOWAY_API_KEY");
        String base = HttpCore.normalizeBaseUrl(
                b.baseUrl != null ? b.baseUrl : envOr("OCTOWAY_BASE_URL", HttpCore.DEFAULT_BASE_URL));
        OkHttpClient client = b.httpClient;
        this.ownedClient = client == null ? new OkHttpClient() : null;
        HttpCore http = new HttpCore(
                client != null ? client : ownedClient,
                base,
                key,
                b.timeout,
                b.maxRetries,
                new LinkedHashMap<String, String>(b.headers),
                "octoway-java/" + Version.VERSION + " java/" + System.getProperty("java.version"));
        this.chat = new Chat(http);
        this.messages = new Messages(http);
        this.responses = new Responses(http);
        this.models = new Models(http);
        this.tasks = new Tasks(http);
        this.image = new ImageApi(http);
        this.video = new VideoApi(http);
        this.music = new MusicApi(http);
        this.asr = new AsrApi(http);
        this.ffmpeg = new FfmpegApi(http);
        this.tts = new TtsApi(http);
    }

    private static String envOr(String name, String fallback) {
        String v = System.getenv(name);
        return v == null || v.isEmpty() ? fallback : v;
    }

    /** A client configured from the environment: {@code OCTOWAY_API_KEY} and optionally {@code OCTOWAY_BASE_URL}. */
    public static Octoway create() {
        return builder().build();
    }

    public static Builder builder() {
        return new Builder();
    }

    /** {@code POST /v1/chat/completions} (OpenAI protocol). */
    public Chat chat() {
        return chat;
    }

    /** {@code POST /v1/messages} (Anthropic protocol). */
    public Messages messages() {
        return messages;
    }

    /** {@code POST /v1/responses} (OpenAI Responses protocol). */
    public Responses responses() {
        return responses;
    }

    /** The public model catalog. */
    public Models models() {
        return models;
    }

    /** Generic async task API, for models that have no generated method yet. */
    public Tasks tasks() {
        return tasks;
    }

    public ImageApi image() {
        return image;
    }

    public VideoApi video() {
        return video;
    }

    public MusicApi music() {
        return music;
    }

    /** Speech recognition. */
    public AsrApi asr() {
        return asr;
    }

    public FfmpegApi ffmpeg() {
        return ffmpeg;
    }

    /** Text to speech. */
    public TtsApi tts() {
        return tts;
    }

    /** Releases the connections of the HTTP client this SDK created. A client you passed in is left alone. */
    @Override
    public void close() {
        if (ownedClient != null) {
            ownedClient.dispatcher().executorService().shutdown();
            ownedClient.connectionPool().evictAll();
        }
    }

    public static final class Builder {
        private String apiKey;
        private String baseUrl;
        private Duration timeout = Duration.ofMinutes(10);
        private int maxRetries = 2;
        private OkHttpClient httpClient;
        private final Map<String, String> headers = new LinkedHashMap<String, String>();

        /** Defaults to the {@code OCTOWAY_API_KEY} environment variable. */
        public Builder apiKey(String apiKey) {
            this.apiKey = apiKey;
            return this;
        }

        /** Defaults to {@code https://api.octoway.ai} (or {@code OCTOWAY_BASE_URL}). A trailing /v1 is ignored. */
        public Builder baseUrl(String baseUrl) {
            this.baseUrl = baseUrl;
            return this;
        }

        /** Per-request timeout (default 10 minutes). For streams it limits the wait between two reads. */
        public Builder timeout(Duration timeout) {
            this.timeout = timeout;
            return this;
        }

        /** Max retries for retryable errors (default 2). Submitting POSTs are retried on 429 only. */
        public Builder maxRetries(int maxRetries) {
            if (maxRetries < 0) {
                throw new IllegalArgumentException("maxRetries must not be negative");
            }
            this.maxRetries = maxRetries;
            return this;
        }

        /** Use your own OkHttp client (proxy, TLS, interceptors). Timeouts set on the SDK still apply per request. */
        public Builder httpClient(OkHttpClient httpClient) {
            this.httpClient = httpClient;
            return this;
        }

        public Builder header(String name, String value) {
            this.headers.put(name, value);
            return this;
        }

        public Octoway build() {
            return new Octoway(this);
        }
    }
}
