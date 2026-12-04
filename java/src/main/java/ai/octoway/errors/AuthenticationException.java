package ai.octoway.errors;

import com.fasterxml.jackson.databind.JsonNode;

/** 401: the API key is missing or invalid. */
public class AuthenticationException extends ApiException {
    private static final long serialVersionUID = 1L;

    public AuthenticationException(int status, String message, String code, String type, JsonNode body, String requestId) {
        super(status, message, code, type, body, requestId);
    }
}
