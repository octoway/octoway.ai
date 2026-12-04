package ai.octoway.internal;

import ai.octoway.TaskResult;
import ai.octoway.TaskStatus;
import com.fasterxml.jackson.databind.JsonNode;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.HashSet;
import java.util.List;
import java.util.Locale;
import java.util.Set;

/** Internal: turns the different channels' task responses into one shape. Not part of the public API. */
public final class TaskSupport {
    private static final Set<String> SUCCESS = set("succeeded", "success", "successful", "completed", "complete", "done", "finished");
    private static final Set<String> FAILED = set("failed", "fail", "failure", "error", "errored", "cancelled", "canceled");
    private static final Set<String> PENDING = set("pending", "queued", "queueing", "submitted", "waiting", "created");

    private TaskSupport() {}

    private static Set<String> set(String... v) {
        return new HashSet<String>(Arrays.asList(v));
    }

    public static TaskStatus normalizeStatus(JsonNode raw) {
        String s = raw == null || raw.isNull() ? "" : raw.asText().trim().toLowerCase(Locale.ROOT);
        if (SUCCESS.contains(s)) {
            return TaskStatus.SUCCEEDED;
        }
        if (FAILED.contains(s)) {
            return TaskStatus.FAILED;
        }
        if (PENDING.contains(s)) {
            return TaskStatus.PENDING;
        }
        return TaskStatus.RUNNING;
    }

    /** {@code resultUrl} may be a single URL, a comma-separated list, a JSON array string, or a real array. */
    public static List<String> parseResultUrls(JsonNode v) {
        List<String> out = new ArrayList<String>();
        collectUrls(v, out);
        return out;
    }

    private static void collectUrls(JsonNode v, List<String> out) {
        if (v == null || v.isNull() || v.isMissingNode()) {
            return;
        }
        if (v.isArray()) {
            for (JsonNode item : v) {
                collectUrls(item, out);
            }
            return;
        }
        String s = v.asText().trim();
        if (s.isEmpty()) {
            return;
        }
        if (s.startsWith("[")) {
            try {
                JsonNode parsed = Json.MAPPER.readTree(s);
                if (parsed != null && parsed.isArray()) {
                    collectUrls(parsed, out);
                    return;
                }
            } catch (Exception ignored) {
                // treat as a plain string
            }
        }
        // split only where a comma is followed by http(s):// so query strings containing commas survive
        for (String part : s.split(",(?=https?://)")) {
            String p = part.trim();
            if (!p.isEmpty()) {
                out.add(p);
            }
        }
    }

    /** Task id from a submit response: envelope {@code {data: "<id>"}} / {@code {data: {id|taskId}}}, or top-level {@code task_id} / {@code id}. */
    public static String extractTaskId(JsonNode body) {
        if (body == null || body.isNull() || body.isMissingNode()) {
            return null;
        }
        if (body.isTextual()) {
            return body.asText().isEmpty() ? null : body.asText();
        }
        JsonNode d = body.get("data");
        if (d != null && d.isTextual() && !d.asText().isEmpty()) {
            return d.asText();
        }
        if (d != null && d.isObject()) {
            String id = firstText(d, "id", "taskId", "task_id");
            if (id != null) {
                return id;
            }
        }
        return firstText(body, "task_id", "taskId", "id");
    }

    private static String firstText(JsonNode n, String... fields) {
        for (String f : fields) {
            JsonNode v = n.get(f);
            if (v != null && !v.isNull() && !v.isContainerNode() && !v.asText().isEmpty() && !(v.isNumber() && v.asLong() == 0)) {
                return v.asText();
            }
        }
        return null;
    }

    private static JsonNode firstNode(JsonNode n, String... fields) {
        for (String f : fields) {
            JsonNode v = n.get(f);
            if (v != null && !v.isNull() && !(v.isTextual() && v.asText().isEmpty())) {
                return v;
            }
        }
        return null;
    }

    /** Turn any channel's query response into a {@link TaskResult}. */
    public static TaskResult normalizeResult(String id, JsonNode body) {
        // envelope channels keep the task in `data`; /v1/videos is flat
        JsonNode t = body != null && body.isObject() && body.get("data") != null && body.get("data").isObject() ? body.get("data") : body;
        if (t == null || !t.isObject()) {
            t = Json.MAPPER.createObjectNode();
        }
        TaskStatus status = normalizeStatus(t.get("status"));
        List<String> urls = parseResultUrls(firstNode(t, "resultUrl", "video_url", "result_url", "url"));

        Double progress = null;
        JsonNode p = t.get("progress");
        if (p != null && p.isNumber()) {
            progress = p.asDouble();
        }

        String errorCode = null;
        String errorMessage = null;
        if (status == TaskStatus.FAILED) {
            JsonNode err = t.get("error");
            if (err != null && err.isObject()) {
                errorCode = Json.textOf(err, "code");
            }
            String msg = Json.textOf(t, "errorMsg");
            if (msg == null) {
                msg = Json.textOf(t, "error_msg");
            }
            if (msg == null && err != null && err.isObject()) {
                msg = Json.textOf(err, "message");
            }
            if (msg == null && err != null && err.isTextual()) {
                msg = err.asText();
            }
            if (msg == null) {
                // the envelope's own msg is "success" even when the task failed, so it is no use as a failure reason
                String env = Json.textOf(body, "msg");
                if (env != null && !env.equalsIgnoreCase("success")) {
                    msg = env;
                }
            }
            errorMessage = msg != null ? msg : "Task failed";
        }
        return new TaskResult(id, status, urls, progress, errorCode, errorMessage, body);
    }
}
