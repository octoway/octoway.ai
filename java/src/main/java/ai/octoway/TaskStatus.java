package ai.octoway;

/** Unified task state. Channels use different raw words (succeeded / success, queued / PROCESSING, ...). */
public enum TaskStatus {
    PENDING,
    RUNNING,
    SUCCEEDED,
    FAILED
}
