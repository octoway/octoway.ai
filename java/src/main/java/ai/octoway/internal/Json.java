package ai.octoway.internal;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.node.NullNode;
import com.fasterxml.jackson.databind.node.TextNode;

/** Internal: the shared JSON mapper. Not part of the public API. */
public final class Json {
    public static final ObjectMapper MAPPER = new ObjectMapper();

    private Json() {}

    /** Parse a response body: JSON when it is JSON, a text node otherwise, a null node when it is empty. */
    public static JsonNode parseLenient(String text) {
        if (text == null || text.isEmpty()) {
            return NullNode.getInstance();
        }
        try {
            return MAPPER.readTree(text);
        } catch (Exception e) {
            return TextNode.valueOf(text);
        }
    }

    public static String stringify(Object value) {
        try {
            return MAPPER.writeValueAsString(value);
        } catch (Exception e) {
            throw new ai.octoway.errors.OctowayException("Could not serialize the request: " + e.getMessage(), e);
        }
    }

    /** Text of a field, or null when it is missing / null / not a scalar. */
    public static String textOf(JsonNode n, String field) {
        if (n == null) {
            return null;
        }
        JsonNode v = n.get(field);
        return v == null || v.isNull() || v.isContainerNode() ? null : v.asText();
    }
}
