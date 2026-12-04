package ai.octoway.errors;

import com.fasterxml.jackson.databind.JsonNode;

/** 503 + {@code model_temporarily_offline}: the model is temporarily offline. Nothing is charged and no task is created; retry later. */
public class ModelOfflineException extends ApiException {
    private static final long serialVersionUID = 1L;

    public ModelOfflineException(int status, String message, String code, String type, JsonNode body, String requestId) {
        super(status, message, code, type, body, requestId);
    }
}
