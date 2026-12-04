package ai.octoway.errors;

/** {@code waitFor()} gave up before the task finished. The task itself keeps running and can still be queried. */
public class TaskTimeoutException extends OctowayException {
    private static final long serialVersionUID = 1L;

    private final String taskId;

    public TaskTimeoutException(String taskId, long timeoutMillis) {
        super("Task " + taskId + " did not finish within " + timeoutMillis + " ms.");
        this.taskId = taskId;
    }

    public String getTaskId() {
        return taskId;
    }
}
