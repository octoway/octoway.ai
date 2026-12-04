package ai.octoway;

import com.fasterxml.jackson.databind.JsonNode;
import java.util.Collections;
import java.util.List;

/** The state of a task, with the same fields whatever channel produced it. */
public final class TaskResult {
    private final String id;
    private final TaskStatus status;
    private final List<String> resultUrls;
    private final Double progress;
    private final String errorCode;
    private final String errorMessage;
    private final JsonNode raw;

    public TaskResult(
            String id,
            TaskStatus status,
            List<String> resultUrls,
            Double progress,
            String errorCode,
            String errorMessage,
            JsonNode raw) {
        this.id = id;
        this.status = status;
        this.resultUrls = Collections.unmodifiableList(resultUrls);
        this.progress = progress;
        this.errorCode = errorCode;
        this.errorMessage = errorMessage;
        this.raw = raw;
    }

    public String getId() {
        return id;
    }

    public TaskStatus getStatus() {
        return status;
    }

    /** First result URL once succeeded (image / video / audio / report ...); null if there is none. */
    public String getResultUrl() {
        return resultUrls.isEmpty() ? null : resultUrls.get(0);
    }

    /** All result URLs (multiple images, several songs, ...). */
    public List<String> getResultUrls() {
        return resultUrls;
    }

    /**
     * Whatever the channel reports (usually 0-100, a few use 0-1); null if absent. Use {@link #getStatus()}, not this,
     * to decide whether a task is done.
     */
    public Double getProgress() {
        return progress;
    }

    /** Failure reason code, only when {@code status == FAILED} and the channel gave one. */
    public String getErrorCode() {
        return errorCode;
    }

    /** Failure reason, only when {@code status == FAILED}. */
    public String getErrorMessage() {
        return errorMessage;
    }

    /** The raw server response. Channel-specific fields (Suno clips, FFmpeg probe data, ...) live here. */
    public JsonNode getRaw() {
        return raw;
    }

    @Override
    public String toString() {
        return "TaskResult{id=" + id + ", status=" + status + ", resultUrls=" + resultUrls + "}";
    }
}
