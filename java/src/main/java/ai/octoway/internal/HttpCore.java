package ai.octoway.internal;

import ai.octoway.RequestOptions;
import ai.octoway.errors.ApiConnectionException;
import ai.octoway.errors.ApiException;
import ai.octoway.errors.ApiTimeoutException;
import ai.octoway.errors.ErrorInfo;
import ai.octoway.errors.OctowayException;
import ai.octoway.Upload;
import com.fasterxml.jackson.databind.JsonNode;
import java.io.IOException;
import java.io.InterruptedIOException;
import java.time.Duration;
import java.time.ZonedDateTime;
import java.time.format.DateTimeFormatter;
import java.util.LinkedHashMap;
import java.util.Locale;
import java.util.Map;
import java.util.concurrent.ThreadLocalRandom;
import okhttp3.HttpUrl;
import okhttp3.MediaType;
import okhttp3.MultipartBody;
import okhttp3.OkHttpClient;
import okhttp3.Request;
import okhttp3.RequestBody;
import okhttp3.Response;
import okhttp3.ResponseBody;

/**
 * Internal: sends requests, maps errors, retries. Not part of the public API.
 *
 * <p>A submitting POST may already have created a task / charged credits on the server, so connection errors,
 * timeouts and 5xx are never blindly re-sent for POST. Only 429 (rejected before processing) is retried for POST.
 */
public final class HttpCore {
    public static final String DEFAULT_BASE_URL = "https://api.octoway.ai";
    private static final MediaType JSON = MediaType.get("application/json; charset=utf-8");

    private final OkHttpClient client;
    private final String baseUrl;
    private final String apiKey;
    private final Duration timeout;
    private final int maxRetries;
    private final Map<String, String> defaultHeaders;
    private final String userAgent;

    public HttpCore(
            OkHttpClient client,
            String baseUrl,
            String apiKey,
            Duration timeout,
            int maxRetries,
            Map<String, String> defaultHeaders,
            String userAgent) {
        this.client = client;
        this.baseUrl = baseUrl;
        this.apiKey = apiKey;
        this.timeout = timeout;
        this.maxRetries = maxRetries;
        this.defaultHeaders = defaultHeaders;
        this.userAgent = userAgent;
    }

    /** Strip trailing slashes and a trailing /v1: the SDK adds the full path itself. */
    public static String normalizeBaseUrl(String url) {
        String u = url.replaceAll("/+$", "");
        return u.endsWith("/v1") ? u.substring(0, u.length() - 3) : u;
    }

    /** Send a request and parse the body as JSON (a text node when it is not JSON). */
    public JsonNode request(HttpRequest req, RequestOptions opts) {
        try (Response res = send(req, opts, false)) {
            ResponseBody body = res.body();
            String text = body == null ? "" : readText(body);
            JsonNode json = Json.parseLenient(text);
            // `/api/octoway/*` business failure: HTTP 200 + { code: not 200, msg }
            if (json.isObject() && json.get("code") != null && json.get("code").isNumber()
                    && json.get("code").asInt() != 200 && json.get("msg") != null && json.get("msg").isTextual()) {
                throw ApiException.create(
                        json.get("code").asInt(), json.get("msg").asText(), null, null, json, res.header("x-request-id"), null);
            }
            return json;
        }
    }

    /** Send a streaming request. The caller must close the returned response. */
    public Response stream(HttpRequest req, RequestOptions opts) {
        return send(req, opts, true);
    }

    private static String readText(ResponseBody body) {
        try {
            return body.string();
        } catch (InterruptedIOException e) {
            throw new ApiTimeoutException(e);
        } catch (IOException e) {
            throw new ApiConnectionException("Connection error while reading the response: " + e.getMessage(), e);
        }
    }

    private HttpUrl url(HttpRequest req) {
        HttpUrl base = HttpUrl.parse(baseUrl + req.path);
        if (base == null) {
            throw new OctowayException("Invalid URL: " + baseUrl + req.path);
        }
        if (req.query.isEmpty()) {
            return base;
        }
        HttpUrl.Builder b = base.newBuilder();
        for (Map.Entry<String, String> e : req.query.entrySet()) {
            b.setQueryParameter(e.getKey(), e.getValue());
        }
        return b.build();
    }

    private RequestBody body(HttpRequest req) {
        if (req.form != null) {
            MultipartBody.Builder mb = new MultipartBody.Builder().setType(MultipartBody.FORM);
            for (HttpRequest.Part p : req.form) {
                if (p.upload != null) {
                    Upload u = p.upload;
                    mb.addFormDataPart(p.name, u.getFilename(), RequestBody.create(u.getData(), MediaType.parse(u.getContentType())));
                } else {
                    mb.addFormDataPart(p.name, p.value);
                }
            }
            return mb.build();
        }
        if (req.jsonBody != null) {
            return RequestBody.create(Json.stringify(req.jsonBody), JSON);
        }
        return req.method.equals("GET") ? null : RequestBody.create(new byte[0], null);
    }

    private Response send(HttpRequest req, RequestOptions opts, boolean stream) {
        if (!req.noAuth && (apiKey == null || apiKey.isEmpty())) {
            throw new OctowayException(
                    "Missing API key. Pass apiKey to the client builder or set the OCTOWAY_API_KEY environment variable.");
        }
        RequestOptions o = opts == null ? RequestOptions.create() : opts;
        int retries = o.getMaxRetries() != null ? o.getMaxRetries() : maxRetries;
        Duration to = o.getTimeout() != null ? o.getTimeout() : timeout;
        boolean idempotent = req.method.equals("GET");

        Map<String, String> headers = new LinkedHashMap<String, String>();
        headers.put("Accept", "application/json");
        headers.putAll(defaultHeaders);
        headers.putAll(o.getHeaders());
        headers.putIfAbsent("User-Agent", userAgent);

        Request.Builder rb = new Request.Builder().url(url(req));
        for (Map.Entry<String, String> h : headers.entrySet()) {
            rb.header(h.getKey(), h.getValue());
        }
        if (!req.noAuth) {
            rb.header("Authorization", "Bearer " + apiKey);
        }
        rb.method(req.method, body(req));
        Request request = rb.build();

        // callTimeout bounds the whole call (including reading the body); a stream has no total limit,
        // only a limit on how long the server may stay silent.
        OkHttpClient.Builder cb = client.newBuilder().readTimeout(to).writeTimeout(to);
        cb.callTimeout(stream ? Duration.ZERO : to);
        OkHttpClient c = cb.build();

        for (int attempt = 0; ; attempt++) {
            Response res;
            try {
                res = c.newCall(request).execute();
            } catch (IOException e) {
                boolean timedOut = e instanceof InterruptedIOException;
                if (Thread.currentThread().isInterrupted()) {
                    throw new OctowayException("Interrupted while waiting for the response.", e);
                }
                if (idempotent && attempt < retries) {
                    sleep(backoffMillis(attempt));
                    continue;
                }
                if (timedOut) {
                    throw new ApiTimeoutException(e);
                }
                throw new ApiConnectionException("Connection error: " + e.getMessage(), e);
            }

            if (res.isSuccessful()) {
                return res;
            }

            // Error response: read the details, then retry or throw
            String requestId = res.header("x-request-id");
            Double retryAfter = retryAfterSeconds(res);
            int status = res.code();
            ResponseBody rbody = res.body();
            String text;
            try {
                text = rbody == null ? "" : readText(rbody);
            } finally {
                res.close();
            }
            JsonNode body = Json.parseLenient(text);
            ErrorInfo info = ErrorInfo.read(body);
            boolean retryable = status == 429
                    || (idempotent && (status == 408 || (status >= 500 && !"model_temporarily_offline".equals(info.code))));
            if (retryable && attempt < retries) {
                sleep(retryAfter != null && retryAfter <= 60 ? (long) (retryAfter * 1000) : backoffMillis(attempt));
                continue;
            }
            throw ApiException.create(
                    status, info.message != null ? info.message : "HTTP " + status, info.code, info.type, body, requestId, retryAfter);
        }
    }

    static long backoffMillis(int attempt) {
        double base = Math.min(500d * Math.pow(2, attempt), 8000d);
        return (long) (base * (0.75 + ThreadLocalRandom.current().nextDouble() * 0.5));
    }

    static Double retryAfterSeconds(Response res) {
        String h = res.header("retry-after");
        if (h == null || h.trim().isEmpty()) {
            return null;
        }
        try {
            return Double.valueOf(h.trim());
        } catch (NumberFormatException ignored) {
            // an HTTP date
        }
        try {
            ZonedDateTime when = ZonedDateTime.parse(h.trim(), DateTimeFormatter.RFC_1123_DATE_TIME.withLocale(Locale.ENGLISH));
            double secs = (when.toInstant().toEpochMilli() - System.currentTimeMillis()) / 1000d;
            return Math.max(0d, secs);
        } catch (RuntimeException ignored) {
            return null;
        }
    }

    public static void sleep(long millis) {
        if (millis <= 0) {
            return;
        }
        try {
            Thread.sleep(millis);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
            throw new OctowayException("Interrupted while waiting.", e);
        }
    }
}
