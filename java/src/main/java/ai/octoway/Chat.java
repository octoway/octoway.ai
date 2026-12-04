package ai.octoway;

import ai.octoway.internal.HttpCore;
import ai.octoway.internal.HttpRequest;
import com.fasterxml.jackson.databind.JsonNode;
import java.util.LinkedHashMap;
import java.util.Map;
import okhttp3.Response;

/** {@code POST /v1/chat/completions} (OpenAI protocol). */
public final class Chat {
    private final Completions completions;

    Chat(HttpCore http) {
        this.completions = new Completions(http);
    }

    public Completions completions() {
        return completions;
    }

    /** Shared by the three chat protocols: POST a JSON object, get either the parsed reply or a stream. */
    static JsonNode create(HttpCore http, String path, Map<String, Object> params, RequestOptions options) {
        Map<String, Object> body = new LinkedHashMap<String, Object>(params);
        body.remove("stream");
        return http.request(HttpRequest.post(path).json(body), options);
    }

    static EventStream stream(HttpCore http, String path, Map<String, Object> params, RequestOptions options) {
        Map<String, Object> body = new LinkedHashMap<String, Object>(params);
        body.put("stream", Boolean.TRUE);
        RequestOptions o = options == null ? RequestOptions.create() : options;
        o.header("Accept", "text/event-stream");
        Response res = http.stream(HttpRequest.post(path).json(body), o);
        return new EventStream(res);
    }

    public static final class Completions {
        private final HttpCore http;

        Completions(HttpCore http) {
            this.http = http;
        }

        /** Non-streaming call: returns the complete reply. */
        public JsonNode create(Map<String, Object> params) {
            return create(params, null);
        }

        public JsonNode create(Map<String, Object> params, RequestOptions options) {
            return Chat.create(http, "/v1/chat/completions", params, options);
        }

        /** Streaming call ({@code stream: true} is set for you). Close the result when you are done. */
        public EventStream stream(Map<String, Object> params) {
            return stream(params, null);
        }

        public EventStream stream(Map<String, Object> params, RequestOptions options) {
            return Chat.stream(http, "/v1/chat/completions", params, options);
        }
    }
}
