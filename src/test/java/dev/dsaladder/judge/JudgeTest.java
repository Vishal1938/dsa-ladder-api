package dev.dsaladder.judge;

import org.junit.jupiter.api.Test;

import java.nio.charset.StandardCharsets;
import java.util.List;
import java.util.Map;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

class JudgeTest {
    private final Judge judge = new Judge(JudgeConfig.defaults());
    private final FunctionSpec sum = FunctionSpec.fromJson(Json.obj(Json.parse(
            "{\"name\":\"total\",\"returns\":\"long\",\"params\":[{\"name\":\"nums\",\"type\":\"int[]\"}]}")));
    private final List<Judge.TestCase> cases = List.of(
            new Judge.TestCase(List.of(List.of(1L, 2L, 3L)), 6L, false),
            new Judge.TestCase(List.of(List.of(-5L)), -5L, true));

    private Verdict judge(String body) {
        return judge.judge(sum, "class Solution { public long total(int[] nums) { " + body + " } }", cases, Compare.EXACT, 1000, true);
    }

    /** The same two cases, stored on disk the way ProblemStore stores every problem's full suite. */
    private TestSuite suiteOnDisk() throws java.io.IOException {
        java.nio.file.Path dir = java.nio.file.Files.createTempDirectory("suite-test");
        TestSuite.writeInput(dir, List.of("[[1,2,3]]", "[[-5]]"));
        java.util.BitSet hidden = new java.util.BitSet();
        hidden.set(1);
        return TestSuite.finish(dir, 2, hidden, List.of("6", "-5"));
    }

    @Test
    void suiteOnDiskJudgesLikeAList() throws Exception {
        TestSuite suite = suiteOnDisk();
        String ok = "class Solution { public long total(int[] nums) { long s = 0; for (int x : nums) s += x; return s; } }";
        Verdict v = judge.judge(sum, ok, suite, Compare.EXACT, 1000, true);
        assertEquals(Verdict.Status.ACCEPTED, v.status());
        assertEquals(2, v.passed());
        String bad = "class Solution { public long total(int[] nums) { long s = 0; for (int x : nums) s += Math.abs(x); return s; } }";
        Verdict w = judge.judge(sum, bad, suite, Compare.EXACT, 1000, true);
        assertEquals(Verdict.Status.WRONG_ANSWER, w.status());
        Verdict.CaseResult last = w.cases().get(w.cases().size() - 1);
        assertTrue(last.hidden());
        assertEquals("[[-5]]", last.input());
        assertEquals("-5", last.expected());
        assertEquals("5", last.actual());
    }

    @Test
    void accepted() {
        Verdict v = judge("long s = 0; for (int x : nums) s += x; return s;");
        assertEquals(Verdict.Status.ACCEPTED, v.status());
        assertEquals(2, v.passed());
    }

    @Test
    void wrongAnswerShowsFailingHiddenCase() {
        Verdict v = judge("long s = 0; for (int x : nums) s += Math.abs(x); return s;");
        assertEquals(Verdict.Status.WRONG_ANSWER, v.status());
        Verdict.CaseResult last = v.cases().get(v.cases().size() - 1);
        assertEquals("[[-5]]", last.input());
        assertEquals("5", last.actual());
    }

    @Test
    void compileErrorPointsAtLine() {
        Verdict v = judge("return y;");
        assertEquals(Verdict.Status.COMPILE_ERROR, v.status());
        assertTrue(v.compileOutput().startsWith("Line 1:"), v.compileOutput());
    }

    @Test
    void runtimeError() {
        Verdict v = judge("return nums[10];");
        assertEquals(Verdict.Status.RUNTIME_ERROR, v.status());
        assertTrue(v.error().contains("ArrayIndexOutOfBoundsException"), v.error());
    }

    @Test
    void timeLimit() {
        Verdict v = judge("while (true) {}");
        assertEquals(Verdict.Status.TIME_LIMIT_EXCEEDED, v.status());
    }

    @Test
    void capturesStdout() {
        Verdict v = judge("System.out.println(\"hi\"); long s = 0; for (int x : nums) s += x; return s;");
        assertEquals("hi\n", v.cases().get(0).stdout());
    }

    /** Four-line source so positions are interesting: line 3, column 9 is the start of the body. */
    private List<Judge.CompileIssue> diagnose(String body) {
        return judge.diagnose(sum, "class Solution {\n    public long total(int[] nums) {\n        " + body + "\n    }\n}\n");
    }

    @Test
    void diagnosePositionsUnknownSymbol() {
        List<Judge.CompileIssue> issues = diagnose("return totl;");
        assertEquals(1, issues.size(), issues.toString());
        Judge.CompileIssue i = issues.get(0);
        assertEquals(3, i.startLine(), issues.toString());
        assertEquals(16, i.startColumn(), issues.toString());
        assertEquals("error", i.severity());
        assertTrue(i.message().contains("cannot find symbol"), i.message());
    }

    @Test
    void diagnoseReportsSignatureMismatch() {
        List<Judge.CompileIssue> issues = judge.diagnose(sum,
                "class Solution {\n    public long sumOf(int[] nums) {\n        return 0;\n    }\n}\n");
        assertEquals(1, issues.size(), issues.toString());
        assertEquals("error", issues.get(0).severity());
        assertTrue(issues.get(0).message().contains("long total(int[] nums)"), issues.get(0).message());
    }

    @Test
    void diagnoseFindsNothingInValidCode() {
        assertEquals(List.of(), diagnose("long s = 0; for (int x : nums) s += x; return s;"));
    }

    @Test
    void unorderedDeepCompare() {
        assertTrue(Compare.UNORDERED_DEEP.equal(Json.parse("[[1,2],[3]]"), Json.parse("[[3],[2,1]]")));
    }

    @Test
    void generatorIsDeterministic() {
        Map<String, Object> spec = Json.obj(Json.parse("{\"seed\":5,\"count\":1,\"args\":[{\"kind\":\"intArray\",\"n\":50,\"min\":-9,\"max\":9}]}"));
        assertEquals(TestGen.expand(spec), TestGen.expand(spec));
    }

    // ------------------------------------------------------------------ design (class) problems

    private static FunctionSpec sampleDesign() {
        try (var in = JudgeTest.class.getResourceAsStream("/judge/sample-design.json")) {
            return FunctionSpec.designFromJson(Json.obj(Json.parse(new String(in.readAllBytes(), StandardCharsets.UTF_8))));
        } catch (Exception e) {
            throw new IllegalStateException(e);
        }
    }

    private static final String MIN_STACK = """
            class MinStack {
                private final Deque<int[]> levels = new ArrayDeque<>();
                public MinStack() { }
                public void push(int x) { levels.push(new int[]{x, levels.isEmpty() ? x : Math.min(x, levels.peek()[1])}); }
                public void pop() { levels.pop(); }
                public int top() { return levels.peek()[0]; }
                public int getMin() { return levels.peek()[1]; }
            }
            """;

    /** push 5, push 7, getMin -> 5, top -> 7, pop, getMin -> 5. The 7 keeps min and top apart. */
    private static final String MIN_STACK_CALLS =
            "[[\"MinStack\",[]],[\"push\",[5]],[\"push\",[7]],[\"getMin\",[]],[\"top\",[]],[\"pop\",[]],[\"getMin\",[]]]";

    private static List<Judge.TestCase> minStackCases(Object expected) {
        return List.of(new Judge.TestCase(List.of(Json.arr(Json.parse(MIN_STACK_CALLS))), expected, false));
    }

    @Test
    void designAccepted() {
        Verdict v = judge.judge(sampleDesign(), "import java.util.*;\n" + MIN_STACK,
                minStackCases(Json.parse("[null,null,null,5,7,null,5]")), Compare.EXACT, 2000, true);
        assertEquals(Verdict.Status.ACCEPTED, v.status(), v.compileOutput() + " " + v.error());
    }

    @Test
    void designWrongAnswerAtOneCall() {
        // getMin returns the top instead of the minimum, so call 3 is the first wrong one
        String broken = MIN_STACK.replace("return levels.peek()[1]; }", "return levels.peek()[0]; }");
        Verdict v = judge.judge(sampleDesign(), "import java.util.*;\n" + broken,
                minStackCases(Json.parse("[null,null,null,5,7,null,5]")), Compare.EXACT, 2000, true);
        assertEquals(Verdict.Status.WRONG_ANSWER, v.status());
        assertEquals("[null,null,null,5,7,null,5]", v.cases().get(0).expected());
        assertEquals("[null,null,null,7,7,null,5]", v.cases().get(0).actual());
    }

    @Test
    void designRuntimeErrorNamesTheCall() {
        List<Judge.TestCase> popEmpty = List.of(new Judge.TestCase(
                List.of(Json.arr(Json.parse("[[\"MinStack\",[]],[\"pop\",[]]]"))), Json.parse("[null,null]"), false));
        Verdict v = judge.judge(sampleDesign(), "import java.util.*;\n" + MIN_STACK, popEmpty, Compare.EXACT, 2000, true);
        assertEquals(Verdict.Status.RUNTIME_ERROR, v.status());
        assertTrue(v.error().contains("call 1"), v.error());
        assertTrue(v.error().contains("pop"), v.error());
    }

    @Test
    void designStarterDoesNotCompile() {
        FunctionSpec spec = sampleDesign();
        Verdict v = judge.judge(spec, spec.starterCode(), minStackCases(null), Compare.EXACT, 2000, true);
        assertEquals(Verdict.Status.COMPILE_ERROR, v.status());
    }

    @Test
    void designSignatureAndParamsAreAdvertised() {
        FunctionSpec spec = sampleDesign();
        assertEquals("class MinStack { MinStack(); void push(int x); void pop(); int top(); int getMin(); }", spec.signature());
        assertEquals(List.of(new FunctionSpec.Param("calls", "Calls")), spec.inputParams());
        assertTrue(Types.matches("Calls", Json.parse("[[\"MinStack\",[]],[\"push\",[5]]]")));
        assertTrue(!Types.matches("Calls", Json.parse("[[\"MinStack\"]]")));
    }

    @Test
    void designMismatchListsTheWholeClass() {
        List<Judge.CompileIssue> issues = judge.diagnose(sampleDesign(),
                "import java.util.*;\nclass MinStack {\n    public MinStack() { }\n    public int getMin() { return 0; }\n}\n");
        assertEquals(1, issues.size(), issues.toString());
        assertTrue(issues.get(0).message().contains("void push(int x)"), issues.get(0).message());
    }

    // ------------------------------------------------------------------ ListNode[] and cyclic lists

    @Test
    void listNodeArrayRoundTrip() {
        FunctionSpec spec = FunctionSpec.fromJson(Json.obj(Json.parse(
                "{\"name\":\"heads\",\"returns\":\"int[]\",\"params\":[{\"name\":\"lists\",\"type\":\"ListNode[]\"}]}")));
        List<Judge.TestCase> cases = List.of(new Judge.TestCase(
                List.of(Json.arr(Json.parse("[[1,2],[3],[4,5,6]]"))), Json.parse("[1,3,4]"), false));
        Verdict v = judge.judge(spec,
                "class Solution { public int[] heads(ListNode[] lists) {"
                        + " int[] out = new int[lists.length];"
                        + " for (int i = 0; i < lists.length; i++) out[i] = lists[i].val;"
                        + " return out; } }",
                cases, Compare.EXACT, 2000, true);
        assertEquals(Verdict.Status.ACCEPTED, v.status(), v.compileOutput() + " " + v.error());
        assertTrue(Types.matches("ListNode[]", Json.parse("[[1,2],[3]]")));
    }

    @Test
    void cycleProblemSeesTheCycle() {
        FunctionSpec spec = FunctionSpec.fromJson(
                Json.obj(Json.parse("{\"name\":\"hasCycle\",\"returns\":\"boolean\",\"params\":[{\"name\":\"head\",\"type\":\"ListNode\"}]}")),
                Json.obj(Json.parse("{\"listArg\":0,\"posArg\":1}")));
        List<Judge.TestCase> cases = List.of(
                new Judge.TestCase(List.of(Json.arr(Json.parse("[3,2,0,-4]")), 1L), true, false),
                new Judge.TestCase(List.of(Json.arr(Json.parse("[1,2]")), -1L), false, true));
        Verdict v = judge.judge(spec,
                "class Solution { public boolean hasCycle(ListNode head) {"
                        + " ListNode slow = head, fast = head;"
                        + " while (fast != null && fast.next != null) {"
                        + "   slow = slow.next; fast = fast.next.next;"
                        + "   if (slow == fast) return true; }"
                        + " return false; } }",
                cases, Compare.EXACT, 2000, true);
        assertEquals(Verdict.Status.ACCEPTED, v.status(), v.compileOutput() + " " + v.error());
        assertEquals(2, v.passed());
        // pos is advertised as an extra input, because the method itself never receives it
        assertEquals(List.of("head", "pos"), spec.inputParams().stream().map(FunctionSpec.Param::name).toList());
    }

    @Test
    void opsGeneratorRespectsNeedsSize() {
        Map<String, Object> spec = Json.obj(Json.parse("""
                {"seed":3,"count":1,"args":[{"kind":"ops","count":40,"ctor":"MinStack","ctorArgs":[],
                 "methods":[{"name":"push","weight":5,"args":[{"kind":"int","min":-9,"max":9}],"sizeDelta":1},
                            {"name":"pop","weight":3,"needsSize":1,"sizeDelta":-1},
                            {"name":"getMin","weight":2,"needsSize":1}]}]}"""));
        List<Object> calls = Json.arr(TestGen.expand(spec).get(0).get(0));
        assertEquals("MinStack", Json.arr(calls.get(0)).get(0));
        int size = 0;
        for (int i = 1; i < calls.size(); i++) {
            String name = (String) Json.arr(calls.get(i)).get(0);
            if (name.equals("push")) size++;
            else {
                assertTrue(size >= 1, "call " + i + " (" + name + ") ran on an empty stack");
                if (name.equals("pop")) size--;
            }
        }
        assertEquals(TestGen.expand(spec), TestGen.expand(spec));
    }
}
