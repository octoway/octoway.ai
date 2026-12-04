import ai.octoway.Octoway;
import ai.octoway.Task;
import ai.octoway.TaskResult;
import ai.octoway.WaitOptions;
import ai.octoway.api.VideoApi;
import ai.octoway.errors.InsufficientCreditsException;
import ai.octoway.errors.TaskFailedException;

/** Generate a video and wait for it. Run with OCTOWAY_API_KEY set. */
public class Video {
    public static void main(String[] args) {
        try (Octoway client = Octoway.create()) {
            Task task = client.video().kling().textToVideo().submit(
                    VideoApi.KlingTextToVideo.Request.builder()
                            .model("kling-2.6")
                            .prompt("A paper boat drifting down a rainy street, cinematic")
                            .build());
            System.out.println("submitted " + task.getId());

            TaskResult result = task.waitFor(WaitOptions.create().onUpdate(r -> System.out.println(r.getStatus())));
            System.out.println(result.getResultUrl());
        } catch (InsufficientCreditsException e) {
            System.err.println("Not enough credits: top up and try again.");
        } catch (TaskFailedException e) {
            System.err.println("Task " + e.getTaskId() + " failed (refunded): " + e.getMessage());
        }
    }
}
