package ai.octoway.internal;

import java.util.ArrayList;
import java.util.List;

/**
 * Internal: parses Server-Sent Events one line at a time (the caller splits lines on \n / \r\n).
 * Joins multi-line data with \n and skips comments.
 */
public final class SseParser {
    /** One dispatched event. */
    public static final class Event {
        public final String event;
        public final String data;

        Event(String event, String data) {
            this.event = event;
            this.data = data;
        }
    }

    private String event;
    private final List<String> data = new ArrayList<String>();

    /** Feed one line (without its terminator). Returns the event that this line completes, or null. */
    public Event feed(String line) {
        if (line.isEmpty()) {
            return flush();
        }
        if (line.charAt(0) == ':') {
            return null; // comment / keep-alive
        }
        int i = line.indexOf(':');
        String field = i < 0 ? line : line.substring(0, i);
        String value = i < 0 ? "" : line.substring(i + 1);
        if (value.startsWith(" ")) {
            value = value.substring(1);
        }
        if (field.equals("event")) {
            event = value;
        } else if (field.equals("data")) {
            data.add(value);
        }
        return null;
    }

    /** Call at the end of the stream: an event that was not followed by a blank line is still delivered. */
    public Event finish() {
        return flush();
    }

    private Event flush() {
        if (data.isEmpty()) {
            event = null;
            return null;
        }
        Event out = new Event(event, String.join("\n", data));
        event = null;
        data.clear();
        return out;
    }
}
