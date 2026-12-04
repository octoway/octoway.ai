package ai.octoway;

import ai.octoway.errors.ApiConnectionException;
import ai.octoway.errors.ApiException;
import ai.octoway.errors.ErrorInfo;
import ai.octoway.errors.OctowayException;
import ai.octoway.internal.Json;
import ai.octoway.internal.SseParser;
import com.fasterxml.jackson.databind.JsonNode;
import java.io.IOException;
import java.util.Iterator;
import java.util.NoSuchElementException;
import okhttp3.Response;
import okio.BufferedSource;

/**
 * A streaming response. Iterate it once (for example with a for-each loop) and close it when done; try-with-resources
 * closes the connection even if you stop early.
 *
 * <p>Each {@code data:} line of the chat protocols (OpenAI / Anthropic) is parsed as JSON and yielded;
 * {@code data: [DONE]} ends the stream. An error event inside the stream is thrown as an {@link ApiException}.
 */
public final class EventStream implements Iterable<JsonNode>, AutoCloseable {
    private final Response response;
    private final BufferedSource source;
    private final SseParser parser = new SseParser();
    private boolean iterated;
    private boolean done;

    EventStream(Response response) {
        this.response = response;
        this.source = response.body().source();
    }

    @Override
    public Iterator<JsonNode> iterator() {
        if (iterated) {
            throw new OctowayException("Cannot iterate a stream twice; create a new request.");
        }
        iterated = true;
        return new Iterator<JsonNode>() {
            private JsonNode next;

            @Override
            public boolean hasNext() {
                if (next == null) {
                    next = readNext();
                }
                return next != null;
            }

            @Override
            public JsonNode next() {
                if (!hasNext()) {
                    throw new NoSuchElementException();
                }
                JsonNode n = next;
                next = null;
                return n;
            }
        };
    }

    /** Cancels the request and releases the connection. Safe to call more than once. */
    @Override
    public void close() {
        done = true;
        response.close();
    }

    private JsonNode readNext() {
        while (!done) {
            SseParser.Event ev;
            try {
                String line = source.readUtf8Line();
                ev = line == null ? parser.finish() : parser.feed(line);
                if (line == null) {
                    done = true;
                }
            } catch (IOException e) {
                close();
                throw new ApiConnectionException("Connection error while reading the stream: " + e.getMessage(), e);
            }
            if (ev == null) {
                continue;
            }
            if (ev.data.equals("[DONE]")) {
                close();
                return null;
            }
            JsonNode json;
            try {
                json = Json.MAPPER.readTree(ev.data);
            } catch (IOException e) {
                close();
                String head = ev.data.length() > 200 ? ev.data.substring(0, 200) : ev.data;
                throw new OctowayException("Could not parse stream event: " + head, e);
            }
            // errors inside the stream: OpenAI sends data:{error:{...}}, Anthropic sends `event: error`
            boolean isError = "error".equals(ev.event) || (json != null && json.isObject() && json.has("error") && !json.has("choices"));
            if (isError) {
                ErrorInfo info = ErrorInfo.read(json);
                close();
                throw ApiException.create(
                        response.code(), info.message != null ? info.message : "Stream error", info.code, info.type, json, null, null);
            }
            return json;
        }
        return null;
    }
}
