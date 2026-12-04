package ai.octoway.errors;

import com.fasterxml.jackson.databind.JsonNode;

/**
 * The server answered with an error: a non-2xx HTTP status, or a {@code {code,msg}} envelope whose code is not 200.
 * Use the subclasses to react to specific cases.
 */
public class ApiException extends OctowayException {
    private static final long serialVersionUID = 1L;

    private final int status;
    private final String code;
    private final String type;
    private final transient JsonNode body;
    private final String requestId;

    public ApiException(int status, String message, String code, String type, JsonNode body, String requestId) {
        super(message);
        this.status = status;
        this.code = code;
        this.type = type;
        this.body = body;
        this.requestId = requestId;
    }

    /** HTTP status, or the envelope code for failures that arrive with HTTP 200. */
    public int getStatus() {
        return status;
    }

    /** Machine-readable code such as {@code invalid_api_key}, {@code insufficient_quota}, {@code model_temporarily_offline}; may be null. */
    public String getCode() {
        return code;
    }

    public String getType() {
        return type;
    }

    /** The parsed error body (or a text node when the body was not JSON). */
    public JsonNode getBody() {
        return body;
    }

    public String getRequestId() {
        return requestId;
    }

    /**
     * Map a response to the matching exception class.
     *
     * @param retryAfter seconds from the {@code Retry-After} header, only used for 429
     */
    public static ApiException create(
            int status, String message, String code, String type, JsonNode body, String requestId, Double retryAfter) {
        switch (status) {
            case 400:
                return new BadRequestException(status, message, code, type, body, requestId);
            case 401:
                return new AuthenticationException(status, message, code, type, body, requestId);
            case 402:
                return new InsufficientCreditsException(status, message, code, type, body, requestId);
            case 403:
                return new PermissionDeniedException(status, message, code, type, body, requestId);
            case 404:
                return new NotFoundException(status, message, code, type, body, requestId);
            case 429:
                return new RateLimitException(status, message, code, type, body, requestId, retryAfter);
            default:
                break;
        }
        if (status == 503 && "model_temporarily_offline".equals(code)) {
            return new ModelOfflineException(status, message, code, type, body, requestId);
        }
        if (status >= 500) {
            return new InternalServerException(status, message, code, type, body, requestId);
        }
        return new ApiException(status, message, code, type, body, requestId);
    }
}
