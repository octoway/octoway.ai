package ai.octoway;

import java.util.LinkedHashMap;
import java.util.Map;

/** Small helper for the chat endpoints, whose parameters are plain JSON objects. */
public final class Params {
    private Params() {}

    /**
     * Build a JSON object from alternating keys and values: {@code Params.of("model", "gpt-5", "temperature", 0.2)}.
     * Entries whose value is null are left out.
     */
    public static Map<String, Object> of(Object... keysAndValues) {
        if (keysAndValues.length % 2 != 0) {
            throw new IllegalArgumentException("Params.of needs key/value pairs");
        }
        Map<String, Object> m = new LinkedHashMap<String, Object>();
        for (int i = 0; i < keysAndValues.length; i += 2) {
            if (!(keysAndValues[i] instanceof String)) {
                throw new IllegalArgumentException("Params.of: key #" + (i / 2) + " is not a String");
            }
            if (keysAndValues[i + 1] != null) {
                m.put((String) keysAndValues[i], keysAndValues[i + 1]);
            }
        }
        return m;
    }
}
