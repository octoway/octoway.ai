package ai.octoway;

import static ai.octoway.TestSupport.builder;
import static ai.octoway.TestSupport.client;
import static ai.octoway.TestSupport.error;
import static ai.octoway.TestSupport.json;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import ai.octoway.errors.ApiConnectionException;
import ai.octoway.errors.ApiException;
import ai.octoway.errors.ApiTimeoutException;
import ai.octoway.errors.AuthenticationException;
import ai.octoway.errors.BadRequestException;
import ai.octoway.errors.InsufficientCreditsException;
import ai.octoway.errors.InternalServerException;
import ai.octoway.errors.ModelOfflineException;
import ai.octoway.errors.NotFoundException;
import ai.octoway.errors.OctowayException;
import ai.octoway.errors.PermissionDeniedException;
import ai.octoway.errors.RateLimitException;
import com.fasterxml.jackson.databind.JsonNode;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.time.Duration;
import java.util.Arrays;
import java.util.regex.Matcher;
import java.util.regex.Pattern;
import okhttp3.mockwebserver.MockResponse;
import okhttp3.mockwebserver.MockWebServer;
import okhttp3.mockwebserver.RecordedRequest;
import okhttp3.mockwebserver.SocketPolicy;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

class HttpTest {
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

    private JsonNode chat(Octoway c) {
        return c.chat().completions().create(Params.of("model", "m", "messages", Arrays.asList(Params.of("role", "user", "content", "hi"))));
    }

    @Test
    void versionMatchesPom() throws IOException {
        String pom = new String(Files.readAllBytes(Paths.get("pom.xml")), StandardCharsets.UTF_8);
        Matcher m = Pattern.compile("<artifactId>octoway-sdk</artifactId>\\s*<version>([^<]+)</version>").matcher(pom);
        assertTrue(m.find());
        assertEquals(m.group(1), Version.VERSION);
    }

    @Test
    void sendsBearerAuthJsonBodyAndUserAgent() throws Exception {
        server.enqueue(json("{\"id\":\"x\",\"choices\":[]}"));
        chat(client(server));
        RecordedRequest r = server.takeRequest();
        assertEquals("/v1/chat/completions", r.getPath());
        assertEquals("Bearer sk-test", r.getHeader("Authorization"));
        assertTrue(r.getHeader("Content-Type").startsWith("application/json"));
        assertTrue(r.getHeader("User-Agent").startsWith("octoway-java/"));
        assertTrue(r.getBody().readUtf8().contains("\"model\":\"m\""));
    }

    @Test
    void baseUrlIgnoresTrailingV1AndSlash() throws Exception {
        server.enqueue(json("{\"data\":[]}"));
        Octoway c = builder(server).baseUrl(server.url("/v1/").toString()).build();
        c.models().list();
        assertEquals("/v1/models", server.takeRequest().getPath());
    }

    @Test
    void modelsListSendsNoKey() throws Exception {
        server.enqueue(json("{\"object\":\"list\",\"data\":[]}"));
        builder(server).apiKey("").build().models().list();
        assertNull(server.takeRequest().getHeader("Authorization"));
    }

    @Test
    void missingKeyFailsBeforeAnyRequest() {
        Octoway c = builder(server).apiKey("").build();
        OctowayException e = assertThrows(OctowayException.class, () -> chat(c));
        assertTrue(e.getMessage().contains("Missing API key"));
        assertEquals(0, server.getRequestCount());
    }

    @Test
    void modelIdsWithSlashesKeepThem() throws Exception {
        server.enqueue(json("{\"id\":\"anthropic/claude-x\"}"));
        client(server).models().retrieve("anthropic/claude-x");
        assertEquals("/v1/models/anthropic/claude-x", server.takeRequest().getPath());
    }

    private void expect(int status, String code, Class<? extends ApiException> cls) {
        server.enqueue(error(status, code, "invalid_request_error"));
        ApiException e = assertThrows(cls, () -> client(server).models().list());
        assertEquals(cls, e.getClass());
        assertEquals(status, e.getStatus());
        assertEquals(code, e.getCode());
        assertEquals("msg " + code, e.getMessage());
    }

    @Test
    void mapsStatusesToExceptionClassesWithoutRetrying() {
        expect(400, "invalid_request", BadRequestException.class);
        expect(401, "invalid_api_key", AuthenticationException.class);
        expect(402, "insufficient_quota", InsufficientCreditsException.class);
        expect(403, "model_not_allowed", PermissionDeniedException.class);
        expect(404, "model_not_found", NotFoundException.class);
        assertEquals(5, server.getRequestCount());
    }

    @Test
    void modelOfflineIsTypedAndNeverRetried() {
        server.enqueue(error(503, "model_temporarily_offline", "server_error"));
        assertThrows(ModelOfflineException.class, () -> client(server).models().list());
        assertEquals(1, server.getRequestCount());
    }

    @Test
    void envelopeFailureOnHttp200BecomesAnApiException() {
        server.enqueue(json("{\"code\":500,\"msg\":\"model no longer supported\",\"data\":null}"));
        InternalServerException e = assertThrows(InternalServerException.class, () -> client(server).tasks().submit("kling", Params.of("prompt", "x")));
        assertEquals(500, e.getStatus());
        assertEquals("model no longer supported", e.getMessage());
    }

    @Test
    void cloudflareProblemBodyGivesAReadableMessage() {
        server.enqueue(json(502, "{\"title\":\"Error 502: Bad gateway\",\"detail\":\"The origin returned an invalid response.\"}"));
        InternalServerException e = assertThrows(InternalServerException.class, () -> builder(server).maxRetries(0).build().models().list());
        assertEquals("Error 502: Bad gateway: The origin returned an invalid response.", e.getMessage());
    }

    @Test
    void retries429OnPostAndHonorsRetryAfter() throws Exception {
        server.enqueue(json(429, "{\"error\":{\"message\":\"slow\"}}").setHeader("Retry-After", "0"));
        server.enqueue(json("{\"id\":\"ok\",\"choices\":[]}"));
        assertEquals("ok", chat(client(server)).get("id").asText());
        assertEquals(2, server.getRequestCount());
    }

    @Test
    void givesUpAfterMaxRetriesAndExposesRetryAfter() {
        for (int i = 0; i < 2; i++) {
            server.enqueue(json(429, "{\"error\":{\"message\":\"x\"}}").setHeader("Retry-After", "0"));
        }
        RateLimitException e = assertThrows(RateLimitException.class, () -> chat(builder(server).maxRetries(1).build()));
        assertEquals(Double.valueOf(0), e.getRetryAfter());
        assertEquals(2, server.getRequestCount());
    }

    @Test
    void postIsNotRetriedOn5xxBecauseTheWorkMayExist() {
        server.enqueue(error(502, "bad_gateway", "server_error"));
        server.enqueue(json("{\"code\":200,\"data\":\"t1\"}"));
        assertThrows(InternalServerException.class, () -> client(server).tasks().submit("kling", Params.of("prompt", "x")));
        assertEquals(1, server.getRequestCount());
    }

    @Test
    void getIsRetriedOn5xx() {
        server.enqueue(error(500, "boom", "server_error"));
        server.enqueue(json("{\"object\":\"list\",\"data\":[]}"));
        assertEquals("list", client(server).models().list().get("object").asText());
        assertEquals(2, server.getRequestCount());
    }

    @Test
    void postIsNotRetriedAfterAConnectionError() {
        server.enqueue(new MockResponse().setSocketPolicy(SocketPolicy.DISCONNECT_AT_START));
        server.enqueue(json("{\"code\":200,\"data\":\"t\"}"));
        assertThrows(ApiConnectionException.class, () -> client(server).tasks().submit("kling", Params.of()));
        assertEquals(1, server.getRequestCount());
    }

    @Test
    void timeoutBecomesApiTimeoutException() {
        server.enqueue(new MockResponse().setSocketPolicy(SocketPolicy.NO_RESPONSE));
        Octoway c = builder(server).timeout(Duration.ofMillis(300)).maxRetries(0).build();
        assertThrows(ApiTimeoutException.class, () -> c.tasks().get("kling", "id"));
    }

    @Test
    void perCallOptionsOverrideTheClient() {
        server.enqueue(error(500, "x", "server_error"));
        server.enqueue(json("{}"));
        assertThrows(InternalServerException.class, () -> client(server).models().list(RequestOptions.create().maxRetries(0)));
        assertEquals(1, server.getRequestCount());
    }

}
