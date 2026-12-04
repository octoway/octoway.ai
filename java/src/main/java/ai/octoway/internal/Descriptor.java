package ai.octoway.internal;

import java.util.Arrays;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

/** Internal: generated from the spec, a static description of how to call one capability. */
public final class Descriptor {
    final String id;
    final String method;
    final String path;
    String queryPath;
    boolean multipart;
    String task;
    List<String> pathVars = Collections.emptyList();
    final Map<String, String> formNames = new LinkedHashMap<String, String>();

    private Descriptor(String id, String method, String path) {
        this.id = id;
        this.method = method;
        this.path = path;
    }

    public static Descriptor of(String id, String method, String path) {
        return new Descriptor(id, method, path);
    }

    /** Query path of an async capability; {@code {id}} is the task id. */
    public Descriptor queryPath(String queryPath) {
        this.queryPath = queryPath;
        return this;
    }

    public Descriptor multipart() {
        this.multipart = true;
        return this;
    }

    /** The {@code task} value that must always be sent in the body (Suno). */
    public Descriptor task(String task) {
        this.task = task;
        return this;
    }

    /** Path variable names: taken out of the body and substituted into the path. */
    public Descriptor pathVars(String... names) {
        this.pathVars = Collections.unmodifiableList(Arrays.asList(names));
        return this;
    }

    /** Property name to form field name (multipart {@code image} to {@code image[]}). */
    public Descriptor formName(String property, String field) {
        this.formNames.put(property, field);
        return this;
    }

    public String getId() {
        return id;
    }
}
