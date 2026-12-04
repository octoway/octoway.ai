package ai.octoway;

import java.time.Duration;
import java.util.LinkedHashMap;
import java.util.Map;

/** Per-call overrides of the client settings. Every field is optional. */
public final class RequestOptions {
    private Duration timeout;
    private Integer maxRetries;
    private final Map<String, String> headers = new LinkedHashMap<String, String>();

    public static RequestOptions create() {
        return new RequestOptions();
    }

    /** Total time allowed for this request. For streams it limits the wait between two reads. */
    public RequestOptions timeout(Duration timeout) {
        this.timeout = timeout;
        return this;
    }

    public RequestOptions maxRetries(int maxRetries) {
        if (maxRetries < 0) {
            throw new IllegalArgumentException("maxRetries must not be negative");
        }
        this.maxRetries = maxRetries;
        return this;
    }

    public RequestOptions header(String name, String value) {
        this.headers.put(name, value);
        return this;
    }

    public Duration getTimeout() {
        return timeout;
    }

    public Integer getMaxRetries() {
        return maxRetries;
    }

    public Map<String, String> getHeaders() {
        return headers;
    }
}
