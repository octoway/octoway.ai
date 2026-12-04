package ai.octoway.errors;

/** The request exceeded its timeout. */
public class ApiTimeoutException extends ApiConnectionException {
    private static final long serialVersionUID = 1L;

    public ApiTimeoutException(Throwable cause) {
        super("Request timed out.", cause);
    }
}
