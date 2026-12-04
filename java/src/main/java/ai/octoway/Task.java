package ai.octoway;

import ai.octoway.errors.TaskFailedException;
import ai.octoway.errors.TaskTimeoutException;
import ai.octoway.internal.HttpCore;
import com.fasterxml.jackson.databind.JsonNode;
import java.util.function.Consumer;

/** A submitted asynchronous task. */
public final class Task {
    /** Internal: how a task asks the server for its state. */
    public interface Fetcher {
        TaskResult fetch(String id, RequestOptions options);
    }

    private final String id;
    private final Fetcher fetcher;
    private final JsonNode submitted;

    public Task(String id, Fetcher fetcher, JsonNode submitted) {
        this.id = id;
        this.fetcher = fetcher;
        this.submitted = submitted;
    }

    public String getId() {
        return id;
    }

    /** The raw submit response; null for a task rebuilt from an id. */
    public JsonNode getSubmitted() {
        return submitted;
    }

    /** Query the current state once. */
    public TaskResult get() {
        return fetcher.fetch(id, null);
    }

    public TaskResult get(RequestOptions options) {
        return fetcher.fetch(id, options);
    }

    public TaskResult waitFor() {
        return waitFor(WaitOptions.create());
    }

    /**
     * Poll until the task ends. Returns the result on success, throws {@link TaskFailedException} if the task failed
     * (failed tasks are refunded automatically) and {@link TaskTimeoutException} once the timeout elapses.
     */
    public TaskResult waitFor(WaitOptions options) {
        WaitOptions o = options == null ? WaitOptions.create() : options;
        long timeout = o.getTimeout().toMillis();
        long max = o.getMaxPollInterval().toMillis();
        long interval = o.getPollInterval().toMillis();
        Consumer<TaskResult> onUpdate = o.getOnUpdate();
        long deadline = System.currentTimeMillis() + timeout;
        while (true) {
            TaskResult r = get();
            if (onUpdate != null) {
                onUpdate.accept(r);
            }
            if (r.getStatus() == TaskStatus.SUCCEEDED) {
                return r;
            }
            if (r.getStatus() == TaskStatus.FAILED) {
                String why = r.getErrorMessage() != null ? r.getErrorMessage() : "Task failed";
                throw new TaskFailedException(id, why, r.getRaw());
            }
            long left = deadline - System.currentTimeMillis();
            if (left <= 0) {
                throw new TaskTimeoutException(id, timeout);
            }
            HttpCore.sleep(Math.min(interval, left));
            interval = Math.min(Math.round(interval * 1.3), max);
        }
    }

    @Override
    public String toString() {
        return "Task{id=" + id + "}";
    }

}
