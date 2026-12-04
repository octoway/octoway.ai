package ai.octoway.errors;

import com.fasterxml.jackson.databind.JsonNode;

/** The task was created but ended in failure (failed tasks are refunded automatically). */
public class TaskFailedException extends OctowayException {
    private static final long serialVersionUID = 1L;

    private final String taskId;
    private final transient JsonNode raw;

    public TaskFailedException(String taskId, String message, JsonNode raw) {
        super(message);
        this.taskId = taskId;
        this.raw = raw;
    }

    public String getTaskId() {
        return taskId;
    }

    /** The last raw server response. */
    public JsonNode getRaw() {
        return raw;
    }
}
