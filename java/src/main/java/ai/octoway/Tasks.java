package ai.octoway;

import ai.octoway.errors.OctowayException;
import ai.octoway.internal.HttpCore;
import ai.octoway.internal.HttpRequest;
import ai.octoway.internal.TaskSupport;
import com.fasterxml.jackson.databind.JsonNode;
import java.io.UnsupportedEncodingException;
import java.net.URLEncoder;
import java.util.Map;

/**
 * Generic async task API: {@code /api/octoway/generator/{model}} + {@code /api/octoway/info/{model}}. Prefer the typed
 * methods such as {@code client.video().kling().imageToVideo()}; this is the fallback for new models that have no
 * generated method yet.
 */
public final class Tasks {
    private final HttpCore http;

    Tasks(HttpCore http) {
        this.http = http;
    }

    public Task submit(String model, Map<String, Object> body) {
        return submit(model, body, null);
    }

    public Task submit(String model, Map<String, Object> body, RequestOptions options) {
        JsonNode res = http.request(HttpRequest.post("/api/octoway/generator/" + encode(model)).json(body), options);
        String id = TaskSupport.extractTaskId(res);
        if (id == null) {
            throw new OctowayException("The response did not contain a task id.");
        }
        return new Task(id, (tid, o) -> get(model, tid, o), res);
    }

    public TaskResult get(String model, String id) {
        return get(model, id, null);
    }

    public TaskResult get(String model, String id, RequestOptions options) {
        JsonNode res = http.request(HttpRequest.get("/api/octoway/info/" + encode(model)).query("id", id), options);
        return TaskSupport.normalizeResult(id, res);
    }

    /** Rebuild a {@link Task} from an existing task id. */
    public Task task(String model, String id) {
        return new Task(id, (tid, o) -> get(model, tid, o), null);
    }

    private static String encode(String s) {
        try {
            return URLEncoder.encode(s, "UTF-8").replace("+", "%20");
        } catch (UnsupportedEncodingException e) {
            throw new IllegalStateException(e);
        }
    }
}
