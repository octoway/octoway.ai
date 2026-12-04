package ai.octoway;

import java.time.Duration;
import okhttp3.mockwebserver.MockResponse;
import okhttp3.mockwebserver.MockWebServer;

final class TestSupport {
    private TestSupport() {}

    static Octoway client(MockWebServer server) {
        return builder(server).build();
    }

    static Octoway.Builder builder(MockWebServer server) {
        return Octoway.builder().apiKey("sk-test").baseUrl(server.url("/").toString()).timeout(Duration.ofSeconds(10));
    }

    static MockResponse json(int status, String body) {
        return new MockResponse().setResponseCode(status).setHeader("Content-Type", "application/json").setBody(body);
    }

    static MockResponse json(String body) {
        return json(200, body);
    }

    static MockResponse error(int status, String code, String type) {
        return json(status, "{\"error\":{\"message\":\"msg " + code + "\",\"type\":\"" + type + "\",\"code\":\"" + code + "\"}}");
    }

    static final String SUBMITTED = "{\"code\":200,\"msg\":\"success\",\"data\":\"task-1\"}";
    static final String RUNNING = "{\"code\":200,\"data\":{\"id\":\"task-1\",\"status\":\"processing\"}}";
    static final String DONE =
            "{\"code\":200,\"data\":{\"id\":\"task-1\",\"status\":\"succeeded\",\"resultUrl\":\"https://cdn/x.mp4\"}}";
    static final String FAILED =
            "{\"code\":200,\"data\":{\"id\":\"task-1\",\"status\":\"failed\",\"errorMsg\":\"prompt_unsafe\"}}";

    /** Polls fast so tests do not wait. */
    static WaitOptions fastWait() {
        return WaitOptions.create().pollInterval(Duration.ofMillis(1)).maxPollInterval(Duration.ofMillis(2));
    }
}
