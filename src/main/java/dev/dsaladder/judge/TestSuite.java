package dev.dsaladder.judge;

import java.io.BufferedReader;
import java.io.BufferedWriter;
import java.io.Closeable;
import java.io.IOException;
import java.io.UncheckedIOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.BitSet;
import java.util.List;

/**
 * A problem's full test suite, kept on disk instead of on the heap.
 *
 * <p>Generated tests are large (a book can hold hundreds of MB of JSON), so holding every problem's tests in memory
 * does not scale. A suite is two files: {@code input.txt} is exactly the stdin the harness reads (a count line, then
 * one JSON args array per line) and {@code expected.jsonl} holds one expected answer per line. Only the hidden
 * flags stay in memory.
 */
public final class TestSuite {
    private final Path inputFile;
    private final Path expectedFile;
    private final int size;
    private final BitSet hidden;

    private TestSuite(Path inputFile, Path expectedFile, int size, BitSet hidden) {
        this.inputFile = inputFile;
        this.expectedFile = expectedFile;
        this.size = size;
        this.hidden = hidden;
    }

    public int size() { return size; }
    public boolean hidden(int i) { return hidden.get(i); }
    public Path inputFile() { return inputFile; }
    public Path expectedFile() { return expectedFile; }

    /** Step 1 of writing a suite: the harness's stdin (count line, then one args JSON per line). */
    public static Path writeInput(Path dir, List<String> argLines) throws IOException {
        Files.createDirectories(dir);
        Path input = dir.resolve("input.txt");
        try (BufferedWriter w = Files.newBufferedWriter(input, StandardCharsets.UTF_8)) {
            w.write(Integer.toString(argLines.size()));
            w.write('\n');
            for (String line : argLines) { w.write(line); w.write('\n'); }
        }
        return input;
    }

    /** Step 2: the expected answers, one JSON per line, in the same order as the inputs. */
    public static TestSuite finish(Path dir, int size, BitSet hidden, List<String> expectedLines) throws IOException {
        if (expectedLines.size() != size) throw new IllegalArgumentException("expected " + size + " answers, got " + expectedLines.size());
        Path expected = dir.resolve("expected.jsonl");
        try (BufferedWriter w = Files.newBufferedWriter(expected, StandardCharsets.UTF_8)) {
            for (String line : expectedLines) { w.write(line); w.write('\n'); }
        }
        return new TestSuite(dir.resolve("input.txt"), expected, size, (BitSet) hidden.clone());
    }

    /** Reads the suite front to back: one input line and one expected line per call to {@link #next()}. */
    Cursor open() {
        try {
            return new Cursor(this);
        } catch (IOException e) {
            throw new UncheckedIOException(e);
        }
    }

    static final class Cursor implements Closeable {
        private final TestSuite suite;
        private final BufferedReader in;
        private final BufferedReader exp;
        private int i = -1;
        String input;
        String expectedJson;

        private Cursor(TestSuite suite) throws IOException {
            this.suite = suite;
            this.in = Files.newBufferedReader(suite.inputFile, StandardCharsets.UTF_8);
            this.exp = Files.newBufferedReader(suite.expectedFile, StandardCharsets.UTF_8);
            in.readLine(); // the count line
        }

        boolean next() {
            if (i + 1 >= suite.size) return false;
            try {
                input = in.readLine();
                expectedJson = exp.readLine();
            } catch (IOException e) {
                throw new UncheckedIOException(e);
            }
            i++;
            return input != null && expectedJson != null;
        }

        boolean hidden() { return suite.hidden(i); }

        @Override
        public void close() throws IOException {
            in.close();
            exp.close();
        }
    }
}
