package ai.octoway.errors;

import com.fasterxml.jackson.databind.JsonNode;

/** 404: the model does not exist or has been permanently retired ({@code model_not_found}). */
public class NotFoundException extends ApiException {
    private static final long serialVersionUID = 1L;

    public NotFoundException(int status, String message, String code, String type, JsonNode body, String requestId) {
        super(status, message, code, type, body, requestId);
    }
}
