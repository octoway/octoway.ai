package ai.octoway;

import java.time.Duration;
import java.util.function.Consumer;

/** How {@link Task#waitFor(WaitOptions)} polls. Every field is optional. */
public final class WaitOptions {
    private Duration pollInterval = Duration.ofSeconds(3);
    private Duration maxPollInterval = Duration.ofSeconds(15);
    private Duration timeout = Duration.ofMinutes(30);
    private Consumer<TaskResult> onUpdate;

    public static WaitOptions create() {
        return new WaitOptions();
    }

    /** First polling interval (default 3 s); it slows down gradually up to {@link #maxPollInterval(Duration)}. */
    public WaitOptions pollInterval(Duration d) {
        this.pollInterval = d;
        return this;
    }

    public WaitOptions maxPollInterval(Duration d) {
        this.maxPollInterval = d;
        return this;
    }

    /** Total time to wait (default 30 minutes). On expiry a TaskTimeoutException is thrown; the task itself is unaffected. */
    public WaitOptions timeout(Duration d) {
        this.timeout = d;
        return this;
    }

    /** Called after every poll, e.g. to drive a progress bar. */
    public WaitOptions onUpdate(Consumer<TaskResult> callback) {
        this.onUpdate = callback;
        return this;
    }

    public Duration getPollInterval() {
        return pollInterval;
    }

    public Duration getMaxPollInterval() {
        return maxPollInterval;
    }

    public Duration getTimeout() {
        return timeout;
    }

    public Consumer<TaskResult> getOnUpdate() {
        return onUpdate;
    }
}
