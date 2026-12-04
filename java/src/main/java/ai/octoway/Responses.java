package ai.octoway;

import ai.octoway.internal.HttpCore;
import com.fasterxml.jackson.databind.JsonNode;
import java.util.Map;

/** {@code POST /v1/responses} (OpenAI Responses protocol). */
public final class Responses {
    private final HttpCore http;

    Responses(HttpCore http) {
        this.http = http;
    }

    public JsonNode create(Map<String, Object> params) {
        return create(params, null);
    }

    public JsonNode create(Map<String, Object> params, RequestOptions options) {
        return Chat.create(http, "/v1/responses", params, options);
    }

    /** Streaming call ({@code stream: true} is set for you). Close the result when you are done. */
    public EventStream stream(Map<String, Object> params) {
        return stream(params, null);
    }

    public EventStream stream(Map<String, Object> params, RequestOptions options) {
        return Chat.stream(http, "/v1/responses", params, options);
    }
}
