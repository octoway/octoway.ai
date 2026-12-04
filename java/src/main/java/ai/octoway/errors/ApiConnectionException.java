package ai.octoway.errors;

/** Network-level failure (DNS, connection reset, ...). The request may or may not have reached the server. */
public class ApiConnectionException extends OctowayException {
    private static final long serialVersionUID = 1L;

    public ApiConnectionException(String message, Throwable cause) {
        super(message, cause);
    }
}
