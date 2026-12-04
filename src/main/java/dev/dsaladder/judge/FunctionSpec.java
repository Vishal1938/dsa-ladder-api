package dev.dsaladder.judge;

import java.util.ArrayList;
import java.util.List;
import java.util.Map;

/**
 * What a problem asks the user to write. Usually one method, e.g. {@code long[] rangeSums(int[] nums, int[][] queries)};
 * with {@code design} set it is a whole class instead, and the test input is the list of calls to make on it.
 * Types are Java source types; each must be listed in {@link #CONVERTERS}.
 *
 * @param cycle when set, the test input carries one extra argument (a position) that the harness uses to close the
 *              linked list at {@code listArg} into a cycle before calling the method, which never sees it.
 */
public record FunctionSpec(String name, String returns, List<Param> params, Integer outputArg,
                           Design design, Cycle cycle) {

    public record Param(String name, String type) {}

    /** One method of a design problem. */
    public record Method(String name, String returns, List<Param> params) {}

    /** A class the user implements, instead of a single method. */
    public record Design(String className, List<Param> constructor, List<Method> methods) {}

    /** Turns the list at {@code listArg} into a cycle whose tail points at index {@code posArg}'s value (−1 = none). */
    public record Cycle(int listArg, int posArg) {}

    /** The single test argument of a design problem: the list of [name, [args…]] calls. */
    public static final String CALLS = "Calls";

    /** Java type → name of the converter in the harness class {@code J}. */
    static final Map<String, String> CONVERTERS = Map.ofEntries(
            Map.entry("int", "toInt"), Map.entry("long", "toLong"), Map.entry("double", "toDouble"),
            Map.entry("boolean", "toBoolean"), Map.entry("char", "toChar"), Map.entry("String", "toString"),
            Map.entry("int[]", "toIntArr"), Map.entry("long[]", "toLongArr"), Map.entry("double[]", "toDoubleArr"),
            Map.entry("boolean[]", "toBooleanArr"), Map.entry("char[]", "toCharArr"), Map.entry("String[]", "toStringArr"),
            Map.entry("int[][]", "toIntArr2"), Map.entry("long[][]", "toLongArr2"), Map.entry("char[][]", "toCharArr2"),
            Map.entry("String[][]", "toStringArr2"),
            Map.entry("List<Integer>", "toListInt"), Map.entry("List<Long>", "toListLong"), Map.entry("List<String>", "toListString"),
            Map.entry("List<List<Integer>>", "toListListInt"), Map.entry("List<List<String>>", "toListListString"),
            Map.entry("ListNode", "toListNode"), Map.entry("ListNode[]", "toListNodeArr"), Map.entry("TreeNode", "toTreeNode"));

    public static FunctionSpec fromJson(Map<String, Object> m) {
        return fromJson(m, null);
    }

    /** {@code function} from problem.json, plus its optional top-level {@code cycle} block. */
    public static FunctionSpec fromJson(Map<String, Object> m, Map<String, Object> cycleJson) {
        List<Param> ps = paramList(m.get("params"));
        Object oa = m.get("outputArg");
        String ret = (String) m.get("returns");
        if (!"void".equals(ret) && !CONVERTERS.containsKey(ret)) throw new IllegalArgumentException("Unsupported return type: " + ret);
        if ("void".equals(ret) && oa == null) throw new IllegalArgumentException("void functions need outputArg");
        Cycle cyc = null;
        if (cycleJson != null) {
            int listArg = ((Number) cycleJson.get("listArg")).intValue();
            int posArg = ((Number) cycleJson.get("posArg")).intValue();
            if (listArg < 0 || listArg >= ps.size()) throw new IllegalArgumentException("cycle: listArg is not a parameter index");
            if (!"ListNode".equals(ps.get(listArg).type())) throw new IllegalArgumentException("cycle: listArg must be a ListNode parameter");
            if (posArg < 0 || posArg > ps.size()) throw new IllegalArgumentException("cycle: posArg must be an extra input index");
            cyc = new Cycle(listArg, posArg);
        }
        return new FunctionSpec((String) m.get("name"), ret, ps, oa == null ? null : ((Number) oa).intValue(), null, cyc);
    }

    /** {@code design} from problem.json. */
    public static FunctionSpec designFromJson(Map<String, Object> m) {
        String className = (String) m.get("className");
        if (className == null || className.isBlank()) throw new IllegalArgumentException("design needs a className");
        List<Param> ctor = paramList(m.get("constructor"));
        List<Method> methods = new ArrayList<>();
        for (Object o : Json.arr(m.getOrDefault("methods", List.of()))) {
            Map<String, Object> mm = Json.obj(o);
            String ret = (String) mm.get("returns");
            if (!"void".equals(ret) && !CONVERTERS.containsKey(ret)) throw new IllegalArgumentException("Unsupported return type: " + ret);
            methods.add(new Method((String) mm.get("name"), ret, paramList(mm.get("params"))));
        }
        if (methods.isEmpty()) throw new IllegalArgumentException("design needs at least one method");
        // A class whose methods all return void leaves the empty starter compiling, exactly like a void function
        // problem, so report "void" here and let the usual starter check demand a wrong answer instead.
        String ret = methods.stream().allMatch(x -> "void".equals(x.returns())) ? "void" : CALLS;
        return new FunctionSpec(className, ret, List.of(new Param("calls", CALLS)), null,
                new Design(className, ctor, methods), null);
    }

    private static List<Param> paramList(Object json) {
        List<Param> ps = new ArrayList<>();
        for (Object o : Json.arr(json == null ? List.of() : json)) {
            Map<String, Object> p = Json.obj(o);
            String type = (String) p.get("type");
            if (!CONVERTERS.containsKey(type)) throw new IllegalArgumentException("Unsupported parameter type: " + type);
            ps.add(new Param((String) p.get("name"), type));
        }
        return ps;
    }

    /** The class the user's file must declare. */
    public String className() {
        return design == null ? "Solution" : design.className();
    }

    /**
     * The arguments a test case carries, which is the method's parameters plus, for a cycle problem, the extra
     * position used to build the list. This is what the API advertises and what custom inputs are checked against.
     */
    public List<Param> inputParams() {
        if (cycle == null) return params;
        List<Param> all = new ArrayList<>(params);
        all.add(Math.min(cycle.posArg(), all.size()), new Param("pos", "int"));
        return all;
    }

    /** Java code for the harness's {@code call} method. */
    String callSource() {
        if (design != null) return designCallSource();
        StringBuilder sb = new StringBuilder("static Object call(List<Object> a) throws Throwable {\n        Solution s = new Solution();\n");
        for (int i = 0; i < params.size(); i++) {
            Param p = params.get(i);
            sb.append("        ").append(p.type()).append(" p").append(i).append(" = J.")
              .append(CONVERTERS.get(p.type())).append("(a.get(").append(i).append("));\n");
        }
        if (cycle != null) {
            sb.append("        J.linkCycle(p").append(cycle.listArg()).append(", J.toInt(a.get(")
              .append(cycle.posArg()).append(")));\n");
        }
        StringBuilder args = new StringBuilder();
        for (int i = 0; i < params.size(); i++) args.append(i > 0 ? ", " : "").append('p').append(i);
        if ("void".equals(returns)) {
            sb.append("        s.").append(name).append('(').append(args).append(");\n        return p").append(outputArg).append(";\n");
        } else {
            sb.append("        return s.").append(name).append('(').append(args).append(");\n");
        }
        return sb.append("    }").toString();
    }

    /** Walks the list of calls, invoking each one on a single instance and collecting what it returns. */
    private String designCallSource() {
        String cls = design.className();
        StringBuilder sb = new StringBuilder("static Object call(List<Object> a) throws Throwable {\n");
        sb.append("        List<Object> calls = J.L(a.get(0));\n");
        sb.append("        List<Object> out = new ArrayList<>();\n");
        sb.append("        ").append(cls).append(" obj = null;\n");
        sb.append("        for (int i = 0; i < calls.size(); i++) {\n");
        sb.append("            List<Object> one = J.L(calls.get(i));\n");
        sb.append("            String name = (String) one.get(0);\n");
        sb.append("            List<Object> args = one.size() > 1 ? J.L(one.get(1)) : new ArrayList<>();\n");
        sb.append("            try {\n");
        sb.append("                if (name.equals(\"").append(cls).append("\")) {\n");
        sb.append("                    obj = new ").append(cls).append('(').append(convertArgs(design.constructor())).append(");\n");
        sb.append("                    out.add(null);\n");
        sb.append("                }\n");
        for (Method mth : design.methods()) {
            sb.append("                else if (name.equals(\"").append(mth.name()).append("\")) {\n");
            if ("void".equals(mth.returns())) {
                sb.append("                    obj.").append(mth.name()).append('(').append(convertArgs(mth.params())).append(");\n");
                sb.append("                    out.add(null);\n");
            } else {
                sb.append("                    out.add(obj.").append(mth.name()).append('(').append(convertArgs(mth.params())).append("));\n");
            }
            sb.append("                }\n");
        }
        sb.append("                else throw new IllegalStateException(\"no such method\");\n");
        sb.append("            } catch (Throwable e) {\n");
        // keep the user's own stack frames so the verdict can still point at a line of their code
        sb.append("                RuntimeException wrapped = new RuntimeException(\"call \" + i + \", \" + name + \"(): \" + e, e);\n");
        sb.append("                wrapped.setStackTrace(e.getStackTrace());\n");
        sb.append("                throw wrapped;\n");
        sb.append("            }\n");
        sb.append("        }\n");
        sb.append("        return out;\n");
        return sb.append("    }").toString();
    }

    private static String convertArgs(List<Param> ps) {
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < ps.size(); i++)
            sb.append(i > 0 ? ", " : "").append("J.").append(CONVERTERS.get(ps.get(i).type()))
              .append("(args.get(").append(i).append("))");
        return sb.toString();
    }

    private static String declare(List<Param> ps) {
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < ps.size(); i++)
            sb.append(i > 0 ? ", " : "").append(ps.get(i).type()).append(' ').append(ps.get(i).name());
        return sb.toString();
    }

    /** The code shown in the editor when a user opens the problem. */
    public String starterCode() {
        StringBuilder sb = new StringBuilder("import java.util.*;\n\n");
        sb.append(provided());
        if (design != null) {
            sb.append("class ").append(design.className()).append(" {\n\n    public ").append(design.className())
              .append('(').append(declare(design.constructor())).append(") {\n        \n    }\n");
            for (Method mth : design.methods())
                sb.append("\n    public ").append(mth.returns()).append(' ').append(mth.name())
                  .append('(').append(declare(mth.params())).append(") {\n        \n    }\n");
            return sb.append("}\n").toString();
        }
        sb.append("class Solution {\n    public ").append(returns).append(' ').append(name).append('(')
          .append(declare(params)).append(") {\n        \n    }\n}\n");
        return sb.toString();
    }

    /** Comment block describing the node classes a problem hands the user. */
    private String provided() {
        boolean list = "ListNode".equals(returns) || "ListNode[]".equals(returns)
                || params.stream().anyMatch(p -> p.type().startsWith("ListNode"));
        boolean tree = "TreeNode".equals(returns) || params.stream().anyMatch(p -> p.type().equals("TreeNode"));
        StringBuilder sb = new StringBuilder();
        if (list) sb.append("/* Provided for you:\n * class ListNode { int val; ListNode next; ListNode(int val) { this.val = val; } }\n */\n");
        if (tree) sb.append("/* Provided for you:\n * class TreeNode { int val; TreeNode left, right; TreeNode(int val) { this.val = val; } }\n */\n");
        return sb.toString();
    }

    public String signature() {
        if (design != null) {
            StringBuilder sb = new StringBuilder("class ").append(design.className()).append(" { ")
                    .append(design.className()).append('(').append(declare(design.constructor())).append(");");
            for (Method mth : design.methods())
                sb.append(' ').append(mth.returns()).append(' ').append(mth.name())
                  .append('(').append(declare(mth.params())).append(");");
            return sb.append(" }").toString();
        }
        return returns + ' ' + name + '(' + declare(params) + ')';
    }

    /** What the user's code has to declare, for the "your signature doesn't match" message. */
    public String requirement() {
        if (design == null) return "the method\n    public " + signature();
        StringBuilder sb = new StringBuilder("the class ").append(design.className()).append(" with\n    public ")
                .append(design.className()).append('(').append(declare(design.constructor())).append(')');
        for (Method mth : design.methods())
            sb.append("\n    public ").append(mth.returns()).append(' ').append(mth.name())
              .append('(').append(declare(mth.params())).append(')');
        return sb.toString();
    }
}
