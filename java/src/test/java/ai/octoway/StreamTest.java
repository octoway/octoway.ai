package ai.octoway;

import static ai.octoway.TestSupport.client;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import ai.octoway.errors.ApiException;
import ai.octoway.errors.OctowayException;
import ai.octoway.internal.SseParser;
import com.fasterxml.jackson.databind.JsonNode;
import java.io.IOException;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;
import okhttp3.mockwebserver.MockResponse;
import okhttp3.mockwebserver.MockWebServer;
import okhttp3.mockwebserver.RecordedRequest;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

class StreamTest {
    MockWebServer server;

    @BeforeEach
    void start() throws IOException {
        server = new MockWebServer();
        server.start();
    }

    @AfterEach
    void stop() throws IOException {
        server.shutdown();
    }

    private static MockResponse sse(String body) {
        // small chunks so events are split across reads
        return new MockResponse().setHeader("Content-Type", "text/event-stream").setChunkedBody(body, 7);
    }

    private static String frame(String json) {
        return "data: " + json + "\n\n";
    }

    @Test
    void yieldsOpenAiChunksUntilDoneAndAsksForEventStream() throws Exception {
        server.enqueue(sse(
                frame("{\"id\":\"1\",\"choices\":[{\"index\":0,\"delta\":{\"content\":\"Hel\"}}]}")
                        + frame("{\"id\":\"1\",\"choices\":[{\"index\":0,\"delta\":{\"content\":\"lo\"}}]}")
                        + "data: [DONE]\n\n"));
        StringBuilder text = new StringBuilder();
        try (EventStream s = client(server).chat().completions().stream(Params.of("model", "m", "messages", Arrays.asList()))) {
            for (JsonNode ch : s) {
                text.append(ch.get("choices").get(0).get("delta").get("content").asText());
            }
        }
        assertEquals("Hello", text.toString());
        RecordedRequest r = server.takeRequest();
        assertEquals("text/event-stream", r.getHeader("Accept"));
        assertTrue(r.getBody().readUtf8().contains("\"stream\":true"));
    }

    @Test
    void crlfLineEndingsWork() {
        server.enqueue(sse("data: {\"n\":1}\r\n\r\ndata: {\"n\":2}\r\n\r\ndata: [DONE]\r\n\r\n"));
        List<Integer> seen = new ArrayList<Integer>();
        try (EventStream s = client(server).chat().completions().stream(Params.of("model", "m"))) {
            for (JsonNode n : s) {
                seen.add(n.get("n").asInt());
            }
        }
        assertEquals(Arrays.asList(1, 2), seen);
    }

    @Test
    void anthropicErrorEventThrowsAnApiException() {
        server.enqueue(sse("event: error\ndata: {\"type\":\"error\",\"error\":{\"type\":\"overloaded_error\",\"message\":\"busy\"}}\n\n"));
        EventStream s = client(server).messages().stream(Params.of("model", "m", "max_tokens", 5));
        ApiException e = assertThrows(ApiException.class, () -> {
            for (JsonNode ignored : s) {
                // drain
            }
        });
        assertEquals("busy", e.getMessage());
        assertEquals("overloaded_error", e.getType());
    }

    @Test
    void streamCannotBeIteratedTwice() {
        server.enqueue(sse("data: [DONE]\n\n"));
        EventStream s = client(server).chat().completions().stream(Params.of("model", "m"));
        for (JsonNode ignored : s) {
            // drain
        }
        OctowayException e = assertThrows(OctowayException.class, s::iterator);
        assertTrue(e.getMessage().contains("twice"));
        s.close();
    }

    @Test
    void parserJoinsMultilineDataSkipsCommentsAndFlushesATail() {
        SseParser p = new SseParser();
        assertNull(p.feed(": keep-alive"));
        assertNull(p.feed("data: {\"a\":"));
        assertNull(p.feed("data: 1}"));
        SseParser.Event ev = p.feed("");
        assertNotNull(ev);
        assertEquals("{\"a\":\n1}", ev.data);
        assertNull(p.feed("event: ping"));
        assertNull(p.feed(""), "an event without data is not delivered");
        assertNull(p.feed("data: tail"));
        assertEquals("tail", p.finish().data);
    }

    @Test
    void nonStreamingCreateDropsAStreamFlag() throws Exception {
        server.enqueue(TestSupport.json("{\"id\":\"x\"}"));
        client(server).chat().completions().create(Params.of("model", "m", "stream", true));
        assertTrue(server.takeRequest().getBody().readUtf8().indexOf("stream") < 0);
    }
}
