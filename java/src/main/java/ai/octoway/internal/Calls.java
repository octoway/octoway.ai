package ai.octoway.internal;

import ai.octoway.RequestOptions;
import ai.octoway.Upload;
import ai.octoway.errors.OctowayException;
import com.fasterxml.jackson.databind.JsonNode;
import java.io.UnsupportedEncodingException;
import java.net.URLEncoder;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

/** Internal: turns a descriptor plus parameters into a request. Not part of the public API. */
final class Calls {
    private Calls() {}

    /** Like JavaScript's encodeURIComponent: everything except letters, digits and -_.!~*'() is percent-encoded. */
    static String encode(String s) {
        try {
            return URLEncoder.encode(s, "UTF-8").replace("+", "%20").replace("*", "%2A").replace("%7E", "~")
                    .replace("%21", "!").replace("%27", "'").replace("%28", "(").replace("%29", ")");
        } catch (UnsupportedEncodingException e) {
            throw new IllegalStateException(e);
        }
    }

    /** Envelope {@code {code,msg,data}}: returns {@code data}; any other shape is returned unchanged. */
    static JsonNode unwrapEnvelope(JsonNode body) {
        if (body != null && body.isObject() && body.get("code") != null && body.get("code").isNumber()
                && body.get("msg") != null && body.get("msg").isTextual() && body.has("data")) {
            return body.get("data");
        }
        return body;
    }

    static HttpRequest build(Descriptor d, Map<String, Object> params) {
        Map<String, Object> body = new LinkedHashMap<String, Object>(params);
        if (d.task != null && !body.containsKey("task")) {
            body.put("task", d.task);
        }
        String path = d.path;
        for (String v : d.pathVars) {
            Object val = body.get(v);
            if (val == null || String.valueOf(val).isEmpty()) {
                throw new OctowayException(d.id + ": missing required parameter \"" + v + "\" (used in the request path).");
            }
            path = path.replace("{" + v + "}", encode(String.valueOf(val)));
            body.remove(v);
        }
        HttpRequest req = HttpRequest.of(d.method, path);
        if (d.multipart) {
            return req.form(buildForm(body, d.formNames));
        }
        return req.json(body);
    }

    private static List<HttpRequest.Part> buildForm(Map<String, Object> params, Map<String, String> formNames) {
        List<HttpRequest.Part> parts = HttpRequest.newForm();
        for (Map.Entry<String, Object> e : params.entrySet()) {
            String key = formNames.containsKey(e.getKey()) ? formNames.get(e.getKey()) : e.getKey();
            Object v = e.getValue();
            if (v instanceof List) {
                for (Object item : (List<?>) v) {
                    append(parts, key, item);
                }
            } else {
                append(parts, key, v);
            }
        }
        return parts;
    }

    private static void append(List<HttpRequest.Part> parts, String key, Object v) {
        if (v == null) {
            return;
        }
        if (v instanceof Upload) {
            parts.add(HttpRequest.file(key, (Upload) v));
        } else if (v instanceof Map || v instanceof Iterable) {
            parts.add(HttpRequest.text(key, Json.stringify(v)));
        } else if (v instanceof Double && ((Double) v) % 1 == 0 && Math.abs((Double) v) < 1e15) {
            parts.add(HttpRequest.text(key, String.valueOf(((Double) v).longValue())));
        } else {
            parts.add(HttpRequest.text(key, String.valueOf(v)));
        }
    }

    static JsonNode call(HttpCore http, Descriptor d, Map<String, Object> params, RequestOptions opts) {
        return http.request(build(d, params), opts);
    }
}
