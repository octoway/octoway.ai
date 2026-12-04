package ai.octoway.internal;

import ai.octoway.errors.OctowayException;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.Map;

/** Internal: base class of the generated per-capability request classes. */
public abstract class RequestParams {
    private final Map<String, Object> values;

    protected RequestParams(Map<String, Object> values) {
        this.values = Collections.unmodifiableMap(new LinkedHashMap<String, Object>(values));
    }

    /** The request parameters as they will be sent. */
    public final Map<String, Object> toMap() {
        return values;
    }

    /** Used by the generated builders: fail before any request is sent when a required parameter is missing. */
    public static void require(Map<String, Object> values, String capability, String... names) {
        for (String n : names) {
            Object v = values.get(n);
            if (v == null) {
                throw new OctowayException(capability + ": missing required parameter \"" + n + "\".");
            }
        }
    }
}
