package ai.octoway;

import ai.octoway.errors.OctowayException;
import java.io.ByteArrayOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.net.URLConnection;
import java.nio.file.Files;
import java.nio.file.Path;

/** A file to upload (image edits and other multipart requests). The content is read into memory. */
public final class Upload {
    private final byte[] data;
    private final String filename;
    private final String contentType;

    private Upload(byte[] data, String filename, String contentType) {
        this.data = data;
        this.filename = filename;
        this.contentType = contentType;
    }

    public static Upload ofBytes(byte[] data, String filename) {
        if (data == null) {
            throw new IllegalArgumentException("data must not be null");
        }
        String name = filename == null || filename.isEmpty() ? "file" : filename;
        String type = URLConnection.guessContentTypeFromName(name);
        return new Upload(data, name, type == null ? "application/octet-stream" : type);
    }

    public static Upload ofFile(Path path) {
        try {
            return ofBytes(Files.readAllBytes(path), path.getFileName().toString());
        } catch (IOException e) {
            throw new OctowayException("Could not read " + path + ": " + e.getMessage(), e);
        }
    }

    /** Reads the stream to its end; the stream is not closed. */
    public static Upload ofStream(InputStream in, String filename) {
        try {
            ByteArrayOutputStream out = new ByteArrayOutputStream();
            byte[] buf = new byte[8192];
            int n;
            while ((n = in.read(buf)) >= 0) {
                out.write(buf, 0, n);
            }
            return ofBytes(out.toByteArray(), filename);
        } catch (IOException e) {
            throw new OctowayException("Could not read the upload stream: " + e.getMessage(), e);
        }
    }

    public byte[] getData() {
        return data;
    }

    public String getFilename() {
        return filename;
    }

    public String getContentType() {
        return contentType;
    }
}
