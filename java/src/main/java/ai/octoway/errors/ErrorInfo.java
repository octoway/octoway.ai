package ai.octoway.errors;

import com.fasterxml.jackson.databind.JsonNode;

/** Error details read from a response body. Any field may be null. */
public final class ErrorInfo {
    public final String message;
    public final String code;
    public final String type;

    private ErrorInfo(String message, String code, String type) {
        this.message = message;
        this.code = code;
        this.type = type;
    }

    private static String text(JsonNode n, String field) {
        JsonNode v = n.get(field);
        return v == null || v.isNull() ? null : v.asText();
    }

    /**
     * Read the error details from a response body. Two shapes exist:
     * <ul>
     *   <li>{@code /v1/*}: {@code {"error": {"message","type","code"}}}</li>
     *   <li>{@code /api/octoway/*}: {@code {"code","msg","data"}} (a business failure can arrive with HTTP 200)</li>
     * </ul>
     */
    public static ErrorInfo read(JsonNode body) {
        if (body == null || !body.isObject()) {
            return new ErrorInfo(null, null, null);
        }
        JsonNode err = body.get("error");
        if (err != null && err.isObject()) {
            return new ErrorInfo(text(err, "message"), text(err, "code"), text(err, "type"));
        }
        if (err != null && err.isTextual()) {
            return new ErrorInfo(err.asText(), null, null);
        }
        for (String f : new String[] {"msg", "message"}) {
            JsonNode v = body.get(f);
            if (v != null && v.isTextual()) {
                return new ErrorInfo(v.asText(), null, null);
            }
        }
        // RFC 7807-style problem bodies, e.g. the ones Cloudflare returns when the origin is unreachable
        JsonNode title = body.get("title");
        if (title != null && title.isTextual()) {
            JsonNode detail = body.get("detail");
            String m = detail != null && detail.isTextual() ? title.asText() + ": " + detail.asText() : title.asText();
            return new ErrorInfo(m, null, null);
        }
        return new ErrorInfo(null, null, null);
    }
}
