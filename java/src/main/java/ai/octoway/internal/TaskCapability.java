package ai.octoway.internal;

import ai.octoway.RequestOptions;
import ai.octoway.Task;
import ai.octoway.TaskResult;
import ai.octoway.WaitOptions;
import ai.octoway.errors.OctowayException;
import com.fasterxml.jackson.databind.JsonNode;

/** Internal: base class of generated asynchronous capabilities (submit, then poll for the result). */
public abstract class TaskCapability<R extends RequestParams> {
    private final HttpCore http;
    private final Descriptor descriptor;

    protected TaskCapability(HttpCore http, Descriptor descriptor) {
        this.http = http;
        this.descriptor = descriptor;
    }

    /** Submit only and return a {@link Task} right away (use {@code task.waitFor()} / {@code task.get()} for the result). */
    public Task submit(R request) {
        return submit(request, null);
    }

    public Task submit(R request, RequestOptions options) {
        JsonNode body = Calls.call(http, descriptor, request.toMap(), options);
        String id = TaskSupport.extractTaskId(body);
        if (id == null) {
            throw new OctowayException(descriptor.getId() + ": the response did not contain a task id.");
        }
        return new Task(id, this::query, body);
    }

    /** Submit and wait for completion (the common case). Throws TaskFailedException if the task fails. */
    public TaskResult run(R request) {
        return run(request, null, null);
    }

    public TaskResult run(R request, WaitOptions wait) {
        return run(request, null, wait);
    }

    public TaskResult run(R request, RequestOptions options, WaitOptions wait) {
        return submit(request, options).waitFor(wait);
    }

    /** Rebuild a {@link Task} from its id (for example to keep waiting in another process). */
    public Task task(String id) {
        return new Task(id, this::query, null);
    }

    private TaskResult query(String id, RequestOptions options) {
        String q = descriptor.queryPath;
        if (q == null) {
            throw new OctowayException(descriptor.getId() + ": this capability has no task query endpoint.");
        }
        JsonNode body = http.request(HttpRequest.get(q.replace("{id}", Calls.encode(id))), options);
        return TaskSupport.normalizeResult(id, body);
    }
}
