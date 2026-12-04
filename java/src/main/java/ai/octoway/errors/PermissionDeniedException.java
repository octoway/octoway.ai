package ai.octoway.errors;

import com.fasterxml.jackson.databind.JsonNode;

/** 403: this key is not allowed to use the model. */
public class PermissionDeniedException extends ApiException {
    private static final long serialVersionUID = 1L;

    public PermissionDeniedException(int status, String message, String code, String type, JsonNode body, String requestId) {
        super(status, message, code, type, body, requestId);
    }
}
