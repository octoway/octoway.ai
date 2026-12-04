package ai.octoway.errors;

import com.fasterxml.jackson.databind.JsonNode;

/** 5xx: something went wrong on the server side. */
public class InternalServerException extends ApiException {
    private static final long serialVersionUID = 1L;

    public InternalServerException(int status, String message, String code, String type, JsonNode body, String requestId) {
        super(status, message, code, type, body, requestId);
    }
}
