package ai.octoway.errors;

import com.fasterxml.jackson.databind.JsonNode;

/** 429: too many requests. */
public class RateLimitException extends ApiException {
    private static final long serialVersionUID = 1L;

    private final Double retryAfter;

    public RateLimitException(
            int status, String message, String code, String type, JsonNode body, String requestId, Double retryAfter) {
        super(status, message, code, type, body, requestId);
        this.retryAfter = retryAfter;
    }

    /** Seconds the server asked you to wait ({@code Retry-After}); null if it did not say. */
    public Double getRetryAfter() {
        return retryAfter;
    }
}
