import ai.octoway.EventStream;
import ai.octoway.Octoway;
import ai.octoway.Params;
import com.fasterxml.jackson.databind.JsonNode;
import java.util.Arrays;

/** Chat with streaming. Run with OCTOWAY_API_KEY set. */
public class Chat {
    public static void main(String[] args) {
        try (Octoway client = Octoway.create()) { // reads OCTOWAY_API_KEY
            try (EventStream stream = client.chat().completions().stream(Params.of(
                    "model", "claude-sonnet-5",
                    "messages", Arrays.asList(Params.of("role", "user", "content", "Count to five, one number per line."))))) {
                for (JsonNode chunk : stream) {
                    JsonNode content = chunk.get("choices").get(0).get("delta").get("content");
                    if (content != null && !content.isNull()) {
                        System.out.print(content.asText());
                    }
                }
            }
            System.out.println();
        }
    }
}
