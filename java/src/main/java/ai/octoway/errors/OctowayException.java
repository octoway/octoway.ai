package ai.octoway.errors;

/** Base class of every exception thrown by this SDK. */
public class OctowayException extends RuntimeException {
    private static final long serialVersionUID = 1L;

    public OctowayException(String message) {
        super(message);
    }

    public OctowayException(String message, Throwable cause) {
        super(message, cause);
    }
}
