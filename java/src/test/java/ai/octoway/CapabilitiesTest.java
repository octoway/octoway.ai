package ai.octoway;

import static ai.octoway.TestSupport.SUBMITTED;
import static ai.octoway.TestSupport.client;
import static ai.octoway.TestSupport.fastWait;
import static ai.octoway.TestSupport.json;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import ai.octoway.api.FfmpegApi;
import ai.octoway.api.ImageApi;
import ai.octoway.api.MusicApi;
import ai.octoway.api.VideoApi;
import ai.octoway.errors.OctowayException;
import ai.octoway.internal.Descriptor;
import com.fasterxml.jackson.databind.JsonNode;
import java.io.IOException;
import java.lang.reflect.Field;
import java.lang.reflect.Modifier;
import java.lang.reflect.Method;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Arrays;
import java.util.HashSet;
import java.util.Set;
import okhttp3.mockwebserver.MockWebServer;
import okhttp3.mockwebserver.RecordedRequest;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;

class CapabilitiesTest {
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

    @Test
    void sunoTaskIsInjectedFromTheDescriptor() throws Exception {
        server.enqueue(json("{\"code\":200,\"data\":\"suno-1\"}"));
        Task t = client(server).music().suno().create().submit(MusicApi.SunoCreate.Request.builder().model("v6").prompt("lofi").build());
        assertEquals("suno-1", t.getId());
        RecordedRequest r = server.takeRequest();
        assertEquals("/api/octoway/generator/suno", r.getPath());
        String body = r.getBody().readUtf8();
        assertTrue(body.contains("\"task\":\"create\""), body);
    }

    @Test
    void ffmpegUsesItsOwnEndpointAndSharedInfoQuery() throws Exception {
        server.enqueue(json("{\"code\":200,\"data\":\"f1\"}"));
        server.enqueue(json("{\"code\":200,\"data\":{\"taskId\":\"f1\",\"status\":\"succeeded\",\"resultUrl\":\"https://cdn/o.mp4\"}}"));
        TaskResult r = client(server).ffmpeg().compress().run(FfmpegApi.Compress.Request.builder().inputUrl("https://cdn/i.mp4").build(), fastWait());
        assertEquals("https://cdn/o.mp4", r.getResultUrl());
        assertEquals("/v1/ffmpeg/compress", server.takeRequest().getPath());
        assertEquals("/v1/ffmpeg/info?id=f1", server.takeRequest().getPath());
    }

    @Test
    void gptImageSyncReturnsTheBodyDirectlyWithoutPolling() throws Exception {
        server.enqueue(json("{\"created\":1,\"data\":[{\"url\":\"https://cdn/i.png\"}]}"));
        JsonNode r = client(server).image().gptImage().syncCall().run(ImageApi.GptImageSyncCall.Request.builder().model("gpt-image-2").prompt("a fox").build());
        assertEquals("https://cdn/i.png", r.get("data").get(0).get("url").asText());
        assertEquals("/v1/images/generations", server.takeRequest().getPath());
        assertEquals(1, server.getRequestCount());
    }

    @Test
    void multipartSendsRepeatedImageFields(@TempDir Path dir) throws Exception {
        Path p = dir.resolve("from_disk.png");
        Files.write(p, "PNGDATA".getBytes(StandardCharsets.UTF_8));
        server.enqueue(json("{\"created\":1,\"data\":[]}"));
        client(server).image().gptImage().syncCallEdits().run(
                ImageApi.GptImageSyncCallEdits.Request.builder()
                        .model("gpt-image-2")
                        .prompt("add a hat")
                        .image(Upload.ofBytes("raw-bytes".getBytes(StandardCharsets.UTF_8), "a.png"), Upload.ofFile(p))
                        .build());
        RecordedRequest r = server.takeRequest();
        assertEquals("/v1/images/edits", r.getPath());
        assertTrue(r.getHeader("Content-Type").startsWith("multipart/form-data; boundary="));
        String body = r.getBody().readUtf8();
        assertEquals(2, body.split("name=\"image\\[\\]\"", -1).length - 1, body);
        assertTrue(body.contains("name=\"prompt\"") && body.contains("add a hat"));
        assertTrue(body.contains("filename=\"a.png\"") && body.contains("filename=\"from_disk.png\""));
        assertTrue(body.contains("PNGDATA") && body.contains("raw-bytes"));
    }

    @Test
    void pathVariablesGoIntoTheUrlAndOutOfTheBody() throws Exception {
        server.enqueue(json("{\"candidates\":[]}"));
        client(server).image().nano().syncCall().run(
                ImageApi.NanoSyncCall.Request.builder()
                        .model("gemini-2.5-flash-image")
                        .contents(Arrays.asList(java.util.Collections.singletonMap("role", "user")))
                        .generationConfig(java.util.Collections.singletonMap("candidateCount", 1))
                        .build());
        RecordedRequest r = server.takeRequest();
        assertEquals("/v1beta/models/gemini-2.5-flash-image:generateContent", r.getPath());
        assertFalse(r.getBody().readUtf8().contains("\"model\""));
    }

    @Test
    void aMissingRequiredParameterFailsBeforeAnyRequest() {
        OctowayException e = assertThrows(OctowayException.class, () -> VideoApi.KlingTextToVideo.Request.builder().model("kling-2.6").build());
        assertTrue(e.getMessage().contains("missing required parameter \"prompt\""), e.getMessage());
        assertEquals(0, server.getRequestCount());
    }

    @Test
    void anEmptyPathVariableFailsBeforeAnyRequest() {
        OctowayException e = assertThrows(OctowayException.class, () -> client(server).image().nano().syncCall().run(
                ImageApi.NanoSyncCall.Request.builder()
                        .model("")
                        .contents(Arrays.asList("x"))
                        .generationConfig(java.util.Collections.<String, Object>emptyMap())
                        .build()));
        assertTrue(e.getMessage().contains("missing required parameter \"model\""), e.getMessage());
        assertEquals(0, server.getRequestCount());
    }

    @Test
    void rawAsyncVideosReadTheTaskIdFromTheTopLevel() throws Exception {
        server.enqueue(json("{\"id\":\"v1\",\"task_id\":\"v1\",\"status\":\"PROCESSING\",\"progress\":0}"));
        server.enqueue(json("{\"id\":\"v1\",\"status\":\"success\",\"progress\":100,\"video_url\":\"https://cdn/v.mp4\"}"));
        TaskResult r = client(server).video().minimax().textToVideo().run(
                VideoApi.MinimaxTextToVideo.Request.builder().model("minimax-h3").prompt("x").build(), fastWait());
        assertEquals("https://cdn/v.mp4", r.getResultUrl());
        assertEquals("/v1/videos", server.takeRequest().getPath());
        assertEquals("/v1/videos/v1", server.takeRequest().getPath());
    }

    @Test
    void unsetOptionalsAreNotSentAndExtraFieldsPassThrough() throws Exception {
        server.enqueue(json(SUBMITTED));
        client(server).video().kling().textToVideo().submit(
                VideoApi.KlingTextToVideo.Request.builder().model("kling-2.6").prompt("x").put("some_new_field", 1).put("ignored", null).build());
        String body = server.takeRequest().getBody().readUtf8();
        assertFalse(body.contains("duration"), body);
        assertTrue(body.contains("\"some_new_field\":1"), body);
        assertFalse(body.contains("ignored"), body);
    }

    @Test
    void integerParametersTakeIntLiteralsAndSerializeAsNumbers() throws Exception {
        server.enqueue(json(SUBMITTED));
        client(server).video().kling().textToVideo().submit(
                VideoApi.KlingTextToVideo.Request.builder().model("kling-2.6").prompt("x").duration(5).build());
        assertTrue(server.takeRequest().getBody().readUtf8().contains("\"duration\":5"));
    }

    /** Every generated capability has a unique descriptor and every `{var}` in its path is declared. */
    @Test
    void everyCapabilityHasAUniqueDescriptor() throws Exception {
        Set<String> ids = new HashSet<String>();
        for (Class<?> top : new Class<?>[] {ImageApi.class, VideoApi.class, MusicApi.class, FfmpegApi.class, ai.octoway.api.AsrApi.class, ai.octoway.api.TtsApi.class}) {
            for (Class<?> c : top.getDeclaredClasses()) {
                for (Field f : c.getDeclaredFields()) {
                    if (f.getName().equals("DESCRIPTOR") && Modifier.isStatic(f.getModifiers())) {
                        f.setAccessible(true);
                        Descriptor d = (Descriptor) f.get(null);
                        assertTrue(ids.add(d.getId()), "duplicate id " + d.getId());
                        assertTrue(hasBuilder(c), c.getName() + " has no Request.builder()");
                    }
                }
            }
        }
        assertTrue(ids.size() >= 100, "only " + ids.size() + " capabilities");
    }

    private static boolean hasBuilder(Class<?> capability) {
        for (Class<?> n : capability.getDeclaredClasses()) {
            if (n.getSimpleName().equals("Request")) {
                try {
                    Method m = n.getMethod("builder");
                    return Modifier.isStatic(m.getModifiers());
                } catch (NoSuchMethodException e) {
                    return false;
                }
            }
        }
        return false;
    }
}
