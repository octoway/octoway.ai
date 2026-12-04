package ai.octoway;

import static ai.octoway.TestSupport.DONE;
import static ai.octoway.TestSupport.FAILED;
import static ai.octoway.TestSupport.RUNNING;
import static ai.octoway.TestSupport.SUBMITTED;
import static ai.octoway.TestSupport.client;
import static ai.octoway.TestSupport.fastWait;
import static ai.octoway.TestSupport.json;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertThrows;

import ai.octoway.api.VideoApi;
import ai.octoway.errors.TaskFailedException;
import ai.octoway.errors.TaskTimeoutException;
import ai.octoway.internal.Json;
import ai.octoway.internal.TaskSupport;
import com.fasterxml.jackson.databind.JsonNode;
import java.io.IOException;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.List;
import okhttp3.mockwebserver.MockWebServer;
import okhttp3.mockwebserver.RecordedRequest;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

class TasksTest {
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

    private static JsonNode j(String s) {
        return Json.parseLenient(s);
    }

    private static VideoApi.KlingTextToVideo.Request req() {
        return VideoApi.KlingTextToVideo.Request.builder().model("kling-2.6").prompt("a cat").build();
    }

    @Test
    void statusVocabulariesMapToFourStates() {
        for (String s : new String[] {"succeeded", "success", "SUCCESS", "completed"}) {
            assertEquals(TaskStatus.SUCCEEDED, TaskSupport.normalizeStatus(j("\"" + s + "\"")), s);
        }
        for (String s : new String[] {"failed", "FAILED", "error"}) {
            assertEquals(TaskStatus.FAILED, TaskSupport.normalizeStatus(j("\"" + s + "\"")), s);
        }
        for (String s : new String[] {"queued", "pending"}) {
            assertEquals(TaskStatus.PENDING, TaskSupport.normalizeStatus(j("\"" + s + "\"")), s);
        }
        for (String s : new String[] {"running", "PROCESSING", "whatever"}) {
            assertEquals(TaskStatus.RUNNING, TaskSupport.normalizeStatus(j("\"" + s + "\"")), s);
        }
        assertEquals(TaskStatus.RUNNING, TaskSupport.normalizeStatus(null));
    }

    @Test
    void resultUrlsSingleCommaJsonAndQueryCommas() {
        assertEquals(Arrays.asList("https://a/x.png"), TaskSupport.parseResultUrls(j("\"https://a/x.png\"")));
        assertEquals(Arrays.asList("https://a/1.png", "https://a/2.png"), TaskSupport.parseResultUrls(j("\"https://a/1.png,https://a/2.png\"")));
        assertEquals(Arrays.asList("https://a/1.png", "https://a/2.png"), TaskSupport.parseResultUrls(j("\"[\\\"https://a/1.png\\\",\\\"https://a/2.png\\\"]\"")));
        assertEquals(Arrays.asList("https://a/1.png", "https://a/2.png"), TaskSupport.parseResultUrls(j("[\"https://a/1.png\",\"https://a/2.png\"]")));
        assertEquals(Arrays.asList("https://a/x?sig=a,b"), TaskSupport.parseResultUrls(j("\"https://a/x?sig=a,b\"")));
        assertEquals(Collections.emptyList(), TaskSupport.parseResultUrls(null));
    }

    @Test
    void taskIdFromEverySubmitShape() {
        assertEquals("abc", TaskSupport.extractTaskId(j("{\"code\":200,\"data\":\"abc\"}")));
        assertEquals("t9", TaskSupport.extractTaskId(j("{\"code\":200,\"data\":{\"taskId\":\"t9\"}}")));
        assertEquals("v1", TaskSupport.extractTaskId(j("{\"id\":\"v1\",\"task_id\":\"v1\",\"status\":\"PROCESSING\"}")));
        assertNull(TaskSupport.extractTaskId(j("{\"code\":200,\"data\":null}")));
    }

    @Test
    void normalizesEnvelopeAndFlatResults() {
        TaskResult a = TaskSupport.normalizeResult("1", j("{\"code\":200,\"msg\":\"success\",\"data\":{\"id\":\"1\",\"status\":\"succeeded\",\"resultUrl\":\"https://a/v.mp4\"}}"));
        assertEquals(TaskStatus.SUCCEEDED, a.getStatus());
        assertEquals("https://a/v.mp4", a.getResultUrl());
        TaskResult b = TaskSupport.normalizeResult("2", j("{\"id\":\"2\",\"status\":\"success\",\"progress\":100,\"video_url\":\"https://a/w.mp4\"}"));
        assertEquals("https://a/w.mp4", b.getResultUrl());
        assertEquals(Double.valueOf(100), b.getProgress());
        TaskResult f = TaskSupport.normalizeResult("3", j("{\"id\":\"3\",\"status\":\"failed\",\"error\":{\"code\":\"x\",\"message\":\"bad prompt\"}}"));
        assertEquals("bad prompt", f.getErrorMessage());
        assertEquals("x", f.getErrorCode());
    }

    @Test
    void aFailedEnvelopeDoesNotReportSuccessAsTheReason() {
        TaskResult f = TaskSupport.normalizeResult("3", j("{\"code\":200,\"msg\":\"success\",\"data\":{\"status\":\"failed\"}}"));
        assertEquals("Task failed", f.getErrorMessage());
    }

    @Test
    void submitReturnsATaskAndWaitPollsToSuccess() throws Exception {
        for (String b : new String[] {SUBMITTED, RUNNING, RUNNING, DONE}) {
            server.enqueue(json(b));
        }
        Task task = client(server).video().kling().textToVideo().submit(req());
        assertEquals("task-1", task.getId());
        final List<TaskStatus> seen = new ArrayList<TaskStatus>();
        TaskResult r = task.waitFor(fastWait().onUpdate(x -> seen.add(x.getStatus())));
        assertEquals("https://cdn/x.mp4", r.getResultUrl());
        assertEquals(Arrays.asList(TaskStatus.RUNNING, TaskStatus.RUNNING, TaskStatus.SUCCEEDED), seen);
        RecordedRequest submit = server.takeRequest();
        assertEquals("/api/octoway/generator/kling", submit.getPath());
        RecordedRequest poll = server.takeRequest();
        assertEquals("/api/octoway/info/kling?id=task-1", poll.getPath());
        assertEquals("GET", poll.getMethod());
    }

    @Test
    void runIsSubmitPlusWait() {
        server.enqueue(json(SUBMITTED));
        server.enqueue(json(DONE));
        assertEquals(TaskStatus.SUCCEEDED, client(server).video().kling().textToVideo().run(req(), fastWait()).getStatus());
    }

    @Test
    void failedTaskThrowsWithIdAndReason() {
        server.enqueue(json(SUBMITTED));
        server.enqueue(json(FAILED));
        TaskFailedException e = assertThrows(TaskFailedException.class, () -> client(server).video().kling().textToVideo().run(req(), fastWait()));
        assertEquals("task-1", e.getTaskId());
        assertEquals("prompt_unsafe", e.getMessage());
    }

    @Test
    void timeoutThrowsButTheTaskStaysUsable() {
        server.enqueue(json(SUBMITTED));
        server.enqueue(json(RUNNING));
        server.enqueue(json(RUNNING));
        Task task = client(server).video().kling().textToVideo().submit(req());
        assertThrows(TaskTimeoutException.class, () -> task.waitFor(fastWait().timeout(Duration.ZERO)));
        assertEquals(TaskStatus.RUNNING, task.get().getStatus());
    }

    @Test
    void genericTaskApiForModelsWithoutAGeneratedMethod() throws Exception {
        server.enqueue(json(SUBMITTED));
        server.enqueue(json(DONE));
        Task t = client(server).tasks().submit("brand-new-model", Params.of("prompt", "x"));
        assertEquals(Arrays.asList("https://cdn/x.mp4"), t.waitFor(fastWait()).getResultUrls());
        server.takeRequest();
        assertEquals("/api/octoway/info/brand-new-model?id=task-1", server.takeRequest().getPath());
    }

    @Test
    void rebuildATaskFromAnId() throws Exception {
        server.enqueue(json(DONE));
        assertEquals(TaskStatus.SUCCEEDED, client(server).video().kling().textToVideo().task("abc/1").get().getStatus());
        assertEquals("/api/octoway/info/kling?id=abc%2F1", server.takeRequest().getPath());
    }
}
