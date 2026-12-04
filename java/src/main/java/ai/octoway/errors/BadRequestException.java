package ai.octoway.errors;

import com.fasterxml.jackson.databind.JsonNode;

/** 400: the request is malformed or a parameter is invalid. */
public class BadRequestException extends ApiException {
    private static final long serialVersionUID = 1L;

    public BadRequestException(int status, String message, String code, String type, JsonNode body, String requestId) {
        super(status, message, code, type, body, requestId);
    }
}
