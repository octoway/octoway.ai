package ai.octoway.internal;

import ai.octoway.RequestOptions;
import com.fasterxml.jackson.databind.JsonNode;

/** Internal: base class of generated synchronous capabilities (one request returns the result directly). */
public abstract class DirectCapability<R extends RequestParams> {
    private final HttpCore http;
    private final Descriptor descriptor;

    protected DirectCapability(HttpCore http, Descriptor descriptor) {
        this.http = http;
        this.descriptor = descriptor;
    }

    public JsonNode run(R request) {
        return run(request, null);
    }

    public JsonNode run(R request, RequestOptions options) {
        return Calls.unwrapEnvelope(Calls.call(http, descriptor, request.toMap(), options));
    }
}
