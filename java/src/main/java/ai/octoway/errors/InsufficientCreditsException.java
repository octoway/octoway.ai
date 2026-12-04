package ai.octoway.errors;

import com.fasterxml.jackson.databind.JsonNode;

/** 402: not enough credits. */
public class InsufficientCreditsException extends ApiException {
    private static final long serialVersionUID = 1L;

    public InsufficientCreditsException(int status, String message, String code, String type, JsonNode body, String requestId) {
        super(status, message, code, type, body, requestId);
    }
}
