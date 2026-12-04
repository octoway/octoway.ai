package ai.octoway;

import ai.octoway.internal.HttpCore;
import ai.octoway.internal.HttpRequest;
import com.fasterxml.jackson.databind.JsonNode;
import java.net.URLEncoder;
import java.io.UnsupportedEncodingException;

/** Model catalog (public, no API key needed). */
public final class Models {
    private final HttpCore http;

    Models(HttpCore http) {
        this.http = http;
    }

    public JsonNode list() {
        return list(null);
    }

    public JsonNode list(RequestOptions options) {
        return http.request(HttpRequest.get("/v1/models").noAuth(), options);
    }

    public JsonNode retrieve(String id) {
        return retrieve(id, null);
    }

    /** The id may contain a slash (for example {@code anthropic/claude-x}). */
    public JsonNode retrieve(String id, RequestOptions options) {
        StringBuilder path = new StringBuilder("/v1/models");
        for (String part : id.split("/", -1)) {
            path.append('/').append(encode(part));
        }
        return http.request(HttpRequest.get(path.toString()).noAuth(), options);
    }

    private static String encode(String s) {
        try {
            return URLEncoder.encode(s, "UTF-8").replace("+", "%20");
        } catch (UnsupportedEncodingException e) {
            throw new IllegalStateException(e);
        }
    }
}
