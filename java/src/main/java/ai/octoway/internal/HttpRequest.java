package ai.octoway.internal;

import ai.octoway.Upload;
import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

/** Internal: one request to send. Not part of the public API. */
public final class HttpRequest {
    /** One multipart field: either a text value or an upload. */
    public static final class Part {
        public final String name;
        public final String value;
        public final Upload upload;

        Part(String name, String value, Upload upload) {
            this.name = name;
            this.value = value;
            this.upload = upload;
        }
    }

    final String method;
    final String path;
    final Map<String, String> query = new LinkedHashMap<String, String>();
    Object jsonBody;
    List<Part> form;
    boolean noAuth;

    private HttpRequest(String method, String path) {
        this.method = method;
        this.path = path;
    }

    public static HttpRequest get(String path) {
        return new HttpRequest("GET", path);
    }

    public static HttpRequest post(String path) {
        return new HttpRequest("POST", path);
    }

    public static HttpRequest of(String method, String path) {
        return new HttpRequest(method, path);
    }

    public HttpRequest query(String name, String value) {
        query.put(name, value);
        return this;
    }

    public HttpRequest json(Object body) {
        this.jsonBody = body;
        return this;
    }

    public HttpRequest form(List<Part> parts) {
        this.form = parts;
        return this;
    }

    /** Send no Authorization header (public endpoints such as /v1/models). */
    public HttpRequest noAuth() {
        this.noAuth = true;
        return this;
    }

    public static List<Part> newForm() {
        return new ArrayList<Part>();
    }

    public static Part text(String name, String value) {
        return new Part(name, value, null);
    }

    public static Part file(String name, Upload upload) {
        return new Part(name, null, upload);
    }
}
