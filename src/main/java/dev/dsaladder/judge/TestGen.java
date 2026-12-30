package dev.dsaladder.judge;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.HashMap;
import java.util.HashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.SplittableRandom;

/**
 * Deterministic generators for large test inputs, so the repository stores a short spec instead of megabytes of JSON.
 * Example spec: {@code {"seed":7,"count":2,"args":[{"kind":"intArray","n":100000,"min":-1000,"max":1000},{"kind":"int","min":-50,"max":50}]}}
 */
public final class TestGen {
    private TestGen() {}

    public static List<List<Object>> expand(Map<String, Object> spec) {
        long seed = ((Number) spec.getOrDefault("seed", 1L)).longValue();
        int count = ((Number) spec.getOrDefault("count", 1L)).intValue();
        SplittableRandom rnd = new SplittableRandom(seed);
        List<List<Object>> out = new ArrayList<>();
        for (int c = 0; c < count; c++) {
            List<Object> args = new ArrayList<>();
            for (Object o : Json.arr(spec.get("args"))) args.add(gen(Json.obj(o), args, rnd));
            out.add(args);
        }
        return out;
    }

    private static int i(Map<String, Object> m, String k, int def) {
        Object v = m.get(k);
        return v == null ? def : ((Number) v).intValue();
    }

    private static int size(Map<String, Object> m, SplittableRandom r) {
        if (m.containsKey("n")) return i(m, "n", 1);
        int lo = i(m, "nMin", 1), hi = i(m, "nMax", lo);
        return r.nextInt(lo, hi + 1);
    }

    private static long between(SplittableRandom r, int lo, int hi) { return r.nextLong(lo, (long) hi + 1); }

    private static double probability(Map<String, Object> m, String k) {
        Object v = m.get(k);
        return v == null ? 0 : ((Number) v).doubleValue();
    }

    private static void sortAscending(List<Object> l) {
        l.sort((p, q) -> Long.compare((Long) p, (Long) q));
    }

    /** n random values in [lo, hi], optionally all different. Draw order matches the plain intArray loop. */
    private static List<Object> values(int n, int lo, int hi, boolean distinct, SplittableRandom r) {
        List<Object> l = new ArrayList<>(n);
        if (distinct) {
            if ((long) hi - lo + 1 < n) throw new IllegalArgumentException("\"distinct\" needs max - min + 1 >= n");
            Set<Long> used = new HashSet<>();
            while (l.size() < n) {
                long v = between(r, lo, hi);
                if (used.add(v)) l.add(v);
            }
        } else {
            for (int k = 0; k < n; k++) l.add(between(r, lo, hi));
        }
        return l;
    }

    private static String word(String alphabet, int len, SplittableRandom r) {
        StringBuilder sb = new StringBuilder(len);
        for (int k = 0; k < len; k++) sb.append(alphabet.charAt(r.nextInt(alphabet.length())));
        return sb.toString();
    }

    /** Fisher-Yates, so a shuffled copy keeps exactly the same multiset. */
    private static void shuffle(List<Object> l, SplittableRandom r) {
        for (int k = l.size() - 1; k > 0; k--) {
            int j = r.nextInt(k + 1);
            Object t = l.get(k);
            l.set(k, l.get(j));
            l.set(j, t);
        }
    }

    /** Values stay this far inside long so every intermediate result of a generated expression is exact. */
    private static final long SAFE = 1_000_000_000L;

    /**
     * Appends one postfix expression and returns its value. Operators are only chosen when they are safe,
     * so the token stream never divides by zero and never leaves long.
     */
    private static long postfix(List<Object> tokens, int depth, String ops, int lo, int hi, SplittableRandom r) {
        if (depth <= 0 || r.nextInt(100) < 30) {
            long v = between(r, lo, hi);
            tokens.add(String.valueOf(v));
            return v;
        }
        long a = postfix(tokens, depth - 1, ops, lo, hi, r);
        long b = postfix(tokens, depth - 1, ops, lo, hi, r);
        List<Character> safe = new ArrayList<>();
        for (char c : ops.toCharArray()) {
            if (c == '/' && b == 0) continue;
            if (c == '*' && b != 0 && Math.abs(a) > SAFE / Math.abs(b)) continue;
            if ((c == '+' || c == '-') && Math.abs(a) + Math.abs(b) > SAFE) continue;
            safe.add(c);
        }
        char op = safe.isEmpty() ? '-' : safe.get(r.nextInt(safe.size()));
        tokens.add(String.valueOf(op));
        return switch (op) {
            case '+' -> a + b;
            case '-' -> a - b;
            case '*' -> a * b;
            default -> a / b;
        };
    }

    /** Appends an encoded string like 3[a2[bc]] and returns how many characters it decodes to. */
    private static long nested(StringBuilder sb, int depth, int maxRepeat, String alpha, long cap, SplittableRandom r) {
        long produced = 0;
        int pieces = 1 + r.nextInt(3);
        for (int p = 0; p < pieces && produced < cap; p++) {
            if (depth <= 0 || r.nextInt(100) < 45) {
                int letters = 1 + r.nextInt(3);
                for (int k = 0; k < letters && produced < cap; k++) {
                    sb.append(alpha.charAt(r.nextInt(alpha.length())));
                    produced++;
                }
            } else {
                StringBuilder inner = new StringBuilder();
                long innerLen = nested(inner, depth - 1, maxRepeat, alpha, Math.max(1, (cap - produced) / 2), r);
                if (innerLen == 0) continue;
                long room = Math.max(1, (cap - produced) / innerLen);
                int times = 1 + r.nextInt((int) Math.min(maxRepeat, Math.min(room, Integer.MAX_VALUE)));
                sb.append(times).append('[').append(inner).append(']');
                produced += times * innerLen;
            }
        }
        return produced;
    }

    /**
     * Appends one infix expression and returns its value, evaluated with the usual precedence as it is built so
     * that an operator is only used when it is safe. A unary minus is only placed where it starts a bracket.
     */
    private static long buildExpr(StringBuilder sb, int terms, String ops, boolean parens, boolean spaces,
                                  int lo, int hi, int depth, boolean first, SplittableRandom r) {
        long sum = 0, term = atom(sb, parens, spaces, lo, hi, depth, first, ops, r);
        for (int k = 1; k < terms; k++) {
            StringBuilder next = new StringBuilder();
            long v = atom(next, parens, spaces, lo, hi, depth, false, ops, r);
            List<Character> safe = new ArrayList<>();
            for (char c : ops.toCharArray()) {
                if (c == '/' && v == 0) continue;
                if (c == '*' && v != 0 && Math.abs(term) > SAFE / Math.abs(v)) continue;
                if ((c == '+' || c == '-') && Math.abs(sum) + Math.abs(term) + Math.abs(v) > SAFE) continue;
                safe.add(c);
            }
            char op = safe.isEmpty() ? '-' : safe.get(r.nextInt(safe.size()));
            if (spaces && r.nextBoolean()) sb.append(' ');
            sb.append(op);
            if (spaces && r.nextBoolean()) sb.append(' ');
            sb.append(next);
            switch (op) {
                case '+' -> { sum += term; term = v; }
                case '-' -> { sum += term; term = -v; }
                case '*' -> term = term * v;
                default -> term = term / v;
            }
        }
        return sum + term;
    }

    /** A number, or a bracketed sub-expression, optionally negated when it may start one. */
    private static long atom(StringBuilder sb, boolean parens, boolean spaces, int lo, int hi, int depth,
                             boolean first, String ops, SplittableRandom r) {
        boolean negate = parens && first && r.nextInt(100) < 25;
        if (negate) {
            sb.append('-');
            if (spaces && r.nextBoolean()) sb.append(' ');
        }
        long value;
        if (parens && depth > 0 && r.nextInt(100) < 35) {
            sb.append('(');
            value = buildExpr(sb, 1 + r.nextInt(3), ops, true, spaces, lo, hi, depth - 1, true, r);
            sb.append(')');
        } else {
            value = between(r, lo, hi);
            sb.append(value);
        }
        return negate ? -value : value;
    }

    /** A generated tree: one entry per node, with -1 in {@code left}/{@code right} for "no child". Node 0 is the root. */
    private record Tree(int[] left, int[] right, List<Object> values, int size) {}

    /**
     * Compact level-order array of a generated tree: the root, then two slots for every node in breadth-first
     * order, with trailing nulls trimmed. The children of a null are never listed, which is exactly what the
     * harness's {@code toTreeNode} reads back, so a skewed tree of 10^5 nodes stays about 2 * 10^5 entries
     * instead of the 2^100000 a heap-indexed array would need.
     */
    private static List<Object> levelOrder(Tree t) {
        List<Object> out = new ArrayList<>();
        if (t.size() == 0) return out;
        out.add(t.values().get(0));
        ArrayDeque<Integer> queue = new ArrayDeque<>();
        queue.add(0);
        while (!queue.isEmpty()) {
            int node = queue.poll();
            for (int child : new int[]{t.left()[node], t.right()[node]}) {
                if (child < 0) {
                    out.add(null);
                } else {
                    out.add(t.values().get(child));
                    queue.add(child);
                }
            }
        }
        int end = out.size();
        while (end > 0 && out.get(end - 1) == null) end--;
        return new ArrayList<>(out.subList(0, end));
    }

    /** Values of a generated tree in pre-, in- or postorder, with an explicit stack so a 10^5-deep tree is fine. */
    private static List<Object> traversal(Tree t, String order) {
        List<Object> out = new ArrayList<>();
        if (t.size() == 0) return out;
        ArrayDeque<int[]> stack = new ArrayDeque<>();           // {node, how far through that node we are}
        stack.push(new int[]{0, 0});
        while (!stack.isEmpty()) {
            int[] top = stack.peek();
            int node = top[0];
            if (top[1] == 0) {
                top[1] = 1;
                if (order.equals("preorder")) out.add(t.values().get(node));
                if (t.left()[node] >= 0) stack.push(new int[]{t.left()[node], 0});
            } else if (top[1] == 1) {
                top[1] = 2;
                if (order.equals("inorder")) out.add(t.values().get(node));
                if (t.right()[node] >= 0) stack.push(new int[]{t.right()[node], 0});
            } else {
                stack.pop();
                if (order.equals("postorder")) out.add(t.values().get(node));
            }
        }
        return out;
    }

    /**
     * One of the shapes {@code binaryTree} understands: {@code complete}, {@code skewed} (a chain, with
     * {@code "skewed": "left"} or {@code "right"} to force the direction instead of mixing them) or
     * {@code random}, which hangs each new node off a random node that still has a free side. A random shape
     * honours {@code "maxDepth"} (nodes on a root-to-leaf path) and then stops growing if nowhere is left.
     */
    private static Tree shapedTree(Map<String, Object> m, SplittableRandom r) {
        int n = size(m, r);
        int[] left = new int[Math.max(n, 1)], right = new int[Math.max(n, 1)];
        Arrays.fill(left, -1);
        Arrays.fill(right, -1);
        List<Object> values = values(n, i(m, "min", 0), i(m, "max", 0), Boolean.TRUE.equals(m.get("distinct")), r);
        String shape = (String) m.getOrDefault("shape", "random");
        int size = n;
        if (shape.equals("complete")) {
            for (int k = 0; k < n; k++) {
                if (2 * k + 1 < n) left[k] = 2 * k + 1;
                if (2 * k + 2 < n) right[k] = 2 * k + 2;
            }
        } else if (shape.equals("skewed")) {
            Object side = m.get("skewed");
            for (int k = 1; k < n; k++) {
                if ("left".equals(side) || (side == null && r.nextBoolean())) left[k - 1] = k;
                else right[k - 1] = k;
            }
        } else {
            int maxDepth = i(m, "maxDepth", Integer.MAX_VALUE);
            int[] depth = new int[Math.max(n, 1)];
            List<Integer> open = new ArrayList<>();             // nodes that may still take a child
            if (n > 0) open.add(0);
            for (int k = 1; k < n; k++) {
                if (open.isEmpty()) {
                    size = k;
                    break;
                }
                int pick = r.nextInt(open.size());
                int parent = open.get(pick);
                if (left[parent] < 0 && (right[parent] >= 0 || r.nextBoolean())) left[parent] = k;
                else right[parent] = k;
                depth[k] = depth[parent] + 1;
                if (left[parent] >= 0 && right[parent] >= 0) {
                    open.set(pick, open.get(open.size() - 1));
                    open.remove(open.size() - 1);
                }
                if (depth[k] + 1 < maxDepth) open.add(k);
            }
        }
        return new Tree(left, right, values, size);
    }

    /**
     * Distinct values inserted into a binary search tree. A random insertion order gives a random BST; the
     * {@code skewed} shape is the sorted chain, built directly because inserting sorted values one at a time
     * would make generating the tree quadratic.
     */
    private static Tree bstTree(Map<String, Object> m, SplittableRandom r) {
        int n = size(m, r);
        int[] left = new int[Math.max(n, 1)], right = new int[Math.max(n, 1)];
        Arrays.fill(left, -1);
        Arrays.fill(right, -1);
        List<Object> sorted = values(n, i(m, "min", 0), i(m, "max", 0), true, r);
        sortAscending(sorted);
        if ("skewed".equals(m.getOrDefault("shape", "random"))) {
            boolean descending = "left".equals(m.get("skewed"));
            List<Object> chain = new ArrayList<>(sorted);
            if (descending) Collections.reverse(chain);
            for (int k = 1; k < n; k++) {
                if (descending) left[k - 1] = k;
                else right[k - 1] = k;
            }
            return new Tree(left, right, chain, n);
        }
        List<Object> order = new ArrayList<>(sorted);
        shuffle(order, r);
        List<Object> placed = new ArrayList<>(Math.max(n, 1));
        for (int k = 0; k < n; k++) placed.add(0L);
        if (n > 0) placed.set(0, order.get(0));
        int used = 1;
        for (int k = 1; k < n; k++) {
            long v = (Long) order.get(k);
            int at = 0;
            while (true) {
                if (v < (Long) placed.get(at)) {
                    if (left[at] < 0) {
                        left[at] = used;
                        break;
                    }
                    at = left[at];
                } else {
                    if (right[at] < 0) {
                        right[at] = used;
                        break;
                    }
                    at = right[at];
                }
            }
            placed.set(used++, v);
        }
        return new Tree(left, right, placed, n);
    }

    private static int lengthOf(Object arg) {
        if (arg instanceof String s) return s.length();
        if (arg instanceof List<?> l) return l.size();
        return ((Number) arg).intValue();
    }

    private static Object gen(Map<String, Object> m, List<Object> prev, SplittableRandom r) {
        String kind = (String) m.get("kind");
        switch (kind) {
            case "const": return m.get("value");
            case "int": return between(r, i(m, "min", 0), i(m, "max", 0));
            case "intArray": case "bits": {
                int n = size(m, r);
                int lo = kind.equals("bits") ? 0 : i(m, "min", 0);
                // "maxIsN": true keeps the values inside 1..n (+ maxOffset), which is what the "array as hash table" problems need.
                int hi = kind.equals("bits") ? 1
                        : Boolean.TRUE.equals(m.get("maxIsN")) ? n + i(m, "maxOffset", 0)
                        : i(m, "max", 0);
                List<Object> l = values(n, lo, hi, Boolean.TRUE.equals(m.get("distinct")), r);
                if (Boolean.TRUE.equals(m.get("sorted"))) {
                    sortAscending(l);
                    // "descending": true flips it, for the searches that run the other way round
                    if (Boolean.TRUE.equals(m.get("descending"))) Collections.reverse(l);
                }
                return l;
            }
            case "rotatedSorted": {
                // sorted, then rotated at a random point: the shape the "hidden order" searches need
                int n = size(m, r);
                List<Object> l = values(n, i(m, "min", 0), i(m, "max", 0), Boolean.TRUE.equals(m.get("distinct")), r);
                sortAscending(l);
                int at = r.nextInt(n);
                List<Object> out = new ArrayList<>(n);
                for (int k = 0; k < n; k++) out.add(l.get((at + k) % n));
                return out;
            }
            case "pairsWithSingle": {
                // 2 * pairs + 1 sorted values: every value twice except one
                int pairs = i(m, "pairs", 1), lo = i(m, "min", 0), hi = i(m, "max", 0);
                List<Object> distinct = values(pairs + 1, lo, hi, true, r);
                int single = r.nextInt(distinct.size());
                List<Object> l = new ArrayList<>(2 * pairs + 1);
                for (int k = 0; k < distinct.size(); k++) {
                    l.add(distinct.get(k));
                    if (k != single) l.add(distinct.get(k));
                }
                sortAscending(l);
                return l;
            }
            case "permutationWithRepeat": {
                // a shuffled permutation of 1..n with one entry overwritten by a copy of another, so exactly one
                // value appears twice and exactly one is missing - the shape "one value twice, one gone" promises
                int n = size(m, r);
                if (n < 2) throw new IllegalArgumentException("permutationWithRepeat: needs n >= 2");
                List<Object> l = new ArrayList<>(n);
                for (int k = 1; k <= n; k++) l.add((long) k);
                shuffle(l, r);
                int gone = r.nextInt(n), copied = r.nextInt(n - 1);
                if (copied >= gone) copied++;                                // any slot but the one being overwritten
                l.set(gone, l.get(copied));
                return l;
            }
            case "mountain": {
                // strictly up then strictly down, so the peak is unique
                int n = size(m, r);
                if (n < 3) throw new IllegalArgumentException("mountain: needs n >= 3");
                List<Object> v = values(n, i(m, "min", 0), i(m, "max", 0), true, r);
                sortAscending(v);
                int peak = 1 + r.nextInt(n - 2);
                List<Object> l = new ArrayList<>(n);
                for (int k = 0; k < peak; k++) l.add(v.get(k));              // rising side
                l.add(v.get(n - 1));                                         // the top
                for (int k = n - 2; k >= peak; k--) l.add(v.get(k));         // falling side
                return l;
            }
            case "sortedMatrix": {
                // row-major sorted: reading the rows one after another gives one sorted sequence
                int rows = i(m, "rows", 1), cols = i(m, "cols", 1);
                List<Object> flat = values(rows * cols, i(m, "min", 0), i(m, "max", 0), false, r);
                sortAscending(flat);
                List<Object> out = new ArrayList<>(rows);
                for (int a = 0; a < rows; a++) out.add(new ArrayList<>(flat.subList(a * cols, (a + 1) * cols)));
                return out;
            }
            case "sortedGrid": {
                // every row and every column ascending (descending with "descending": true), but NOT row-major
                int rows = i(m, "rows", 1), cols = i(m, "cols", 1);
                long[][] g = new long[rows][cols];
                for (int a = 0; a < rows; a++)
                    for (int b = 0; b < cols; b++) g[a][b] = between(r, i(m, "min", 0), i(m, "max", 0));
                for (long[] row : g) Arrays.sort(row);
                for (int b = 0; b < cols; b++) {                             // sorting columns keeps the rows sorted
                    long[] col = new long[rows];
                    for (int a = 0; a < rows; a++) col[a] = g[a][b];
                    Arrays.sort(col);
                    for (int a = 0; a < rows; a++) g[a][b] = col[a];
                }
                boolean down = Boolean.TRUE.equals(m.get("descending"));
                List<Object> out = new ArrayList<>(rows);
                for (int a = 0; a < rows; a++) {
                    List<Object> row = new ArrayList<>(cols);
                    for (int b = 0; b < cols; b++) row.add(down ? g[rows - 1 - a][cols - 1 - b] : g[a][b]);
                    out.add(row);
                }
                return out;
            }
            case "bracketString": {
                // balanced with probability balancedProb, otherwise one character is corrupted
                int n = size(m, r) / 2 * 2;                  // a balanced string needs an even length
                String pairs = (String) m.getOrDefault("pairs", "()[]{}");
                int kinds = pairs.length() / 2;
                int[] stack = new int[n / 2 + 1];
                int depth = 0, opensLeft = n / 2;
                StringBuilder sb = new StringBuilder(n);
                for (int k = 0; k < n; k++) {
                    boolean open = depth == 0 || (opensLeft > 0 && r.nextBoolean());
                    if (open) {
                        int which = r.nextInt(kinds);
                        sb.append(pairs.charAt(2 * which));
                        stack[depth++] = which;
                        opensLeft--;
                    } else sb.append(pairs.charAt(2 * stack[--depth] + 1));
                }
                if (n > 0 && r.nextDouble() >= probability(m, "balancedProb"))
                    sb.setCharAt(r.nextInt(n), pairs.charAt(r.nextInt(pairs.length())));
                return sb.toString();
            }
            case "postfixTokens": {
                List<Object> tokens = new ArrayList<>();
                postfix(tokens, i(m, "maxDepth", 3), (String) m.getOrDefault("ops", "+-*/"),
                        i(m, "min", -9), i(m, "max", 9), r);
                return tokens;
            }
            case "unixPath": {
                int parts = i(m, "parts", 1);
                List<Object> names = Json.arr(m.getOrDefault("names", List.of("a", "bin", "usr")));
                StringBuilder sb = new StringBuilder("/");
                for (int k = 0; k < parts; k++) {
                    int pick = r.nextInt(10);
                    if (pick < 6) sb.append((String) names.get(r.nextInt(names.size())));
                    else if (pick < 8) sb.append("..");
                    else sb.append('.');
                    sb.append(r.nextInt(4) == 0 ? "//" : "/");
                }
                return sb.toString();
            }
            case "nestedRepeat": {
                StringBuilder sb = new StringBuilder();
                nested(sb, i(m, "depth", 2), i(m, "maxRepeat", 9),
                        (String) m.getOrDefault("alphabet", "abc"), i(m, "cap", 100000), r);
                return sb.toString();
            }
            case "expression": {
                StringBuilder sb = new StringBuilder();
                buildExpr(sb, i(m, "terms", 3), (String) m.getOrDefault("ops", "+-*/"),
                        Boolean.TRUE.equals(m.get("parens")), Boolean.TRUE.equals(m.get("spaces")),
                        i(m, "min", 1), i(m, "max", 99), 3, true, r);
                return sb.toString();
            }
            case "ops": {
                // A call list for a design problem. `needsSize` keeps a method out until the structure is big
                // enough for it to be legal, and `sizeDelta` tracks how each call changes that size.
                int count = i(m, "count", 1);
                String ctor = (String) m.get("ctor");
                List<Object> ctorArgs = new ArrayList<>();
                for (Object spec : Json.arr(m.getOrDefault("ctorArgs", List.of()))) ctorArgs.add(gen(Json.obj(spec), ctorArgs, r));
                List<Object> calls = new ArrayList<>();
                calls.add(List.of(ctor, ctorArgs));
                List<Map<String, Object>> methods = new ArrayList<>();
                for (Object o : Json.arr(m.get("methods"))) methods.add(Json.obj(o));
                int size = 0;
                for (int k = 0; k < count; k++) {
                    int available = 0;
                    for (Map<String, Object> mm : methods) if (size >= i(mm, "needsSize", 0)) available += i(mm, "weight", 1);
                    if (available == 0) break;
                    int pick = r.nextInt(available);
                    Map<String, Object> chosen = methods.get(0);
                    for (Map<String, Object> mm : methods) {
                        if (size < i(mm, "needsSize", 0)) continue;
                        pick -= i(mm, "weight", 1);
                        if (pick < 0) { chosen = mm; break; }
                    }
                    List<Object> args = new ArrayList<>();
                    for (Object spec : Json.arr(chosen.getOrDefault("args", List.of()))) args.add(gen(Json.obj(spec), args, r));
                    calls.add(List.of((String) chosen.get("name"), args));
                    size = Math.max(0, size + i(chosen, "sizeDelta", 0));
                }
                return calls;
            }
            case "binaryTree": return levelOrder(shapedTree(m, r));
            case "bst": return levelOrder(bstTree(m, r));
            case "treeTraversal": {
                // Both arguments of a "rebuild the tree from two traversals" problem have to describe the *same*
                // tree, so the tree comes from its own "treeSeed" rather than from the case's random stream:
                // two specs with the same treeSeed, n and shape are two orderings of one tree.
                Map<String, Object> spec = new HashMap<>(m);
                spec.put("distinct", Boolean.TRUE);              // traversals only pin down a tree if values differ
                Tree t = shapedTree(spec, new SplittableRandom(i(m, "treeSeed", 1)));
                return traversal(t, (String) m.getOrDefault("order", "preorder"));
            }
            case "treeValue": {
                // A value taken from an earlier tree argument, or (with probability 1 - "exists") one that is not
                // in it, drawn from "min"/"max" so it still obeys the problem's constraints.
                List<?> tree = (List<?>) prev.get(i(m, "of", 0));
                List<Long> present = new ArrayList<>();
                for (Object x : tree) if (x != null) present.add(((Number) x).longValue());
                Object wanted = m.get("exists");
                double keep = wanted == null ? 1 : ((Number) wanted).doubleValue();
                if (present.isEmpty()) return between(r, i(m, "min", 0), i(m, "max", 0));
                if (r.nextDouble() < keep) return present.get(r.nextInt(present.size()));
                Set<Long> seen = new HashSet<>(present);
                int lo = i(m, "min", (int) (long) Collections.min(present));
                int hi = i(m, "max", (int) (long) Collections.max(present));
                for (int attempt = 0; attempt < 200; attempt++) {
                    long v = between(r, lo, hi);
                    if (!seen.contains(v)) return v;
                }
                for (long v = lo; v <= hi; v++) if (!seen.contains(v)) return v;
                return present.get(r.nextInt(present.size()));   // every value in the range is in the tree
            }
            case "sortedPairs": {
                // q pairs [lo, hi] with lo <= hi, for value-range queries
                int q = i(m, "q", 1), lo = i(m, "min", 0), hi = i(m, "max", 0);
                List<Object> l = new ArrayList<>(q);
                for (int k = 0; k < q; k++) {
                    long a = between(r, lo, hi), b = between(r, lo, hi);
                    l.add(List.of(Math.min(a, b), Math.max(a, b)));
                }
                return l;
            }
            case "sortedWithBuffer": {
                // m sorted values followed by n zeros: the shape of "merge b into the free space at the end of a".
                int head = i(m, "m", 0), tail = i(m, "n", 0);
                List<Object> l = new ArrayList<>(head + tail);
                for (int k = 0; k < head; k++) l.add(between(r, i(m, "min", 0), i(m, "max", 0)));
                sortAscending(l);
                for (int k = 0; k < tail; k++) l.add(0L);
                return l;
            }
            case "disjointIntervals": {
                int n = i(m, "n", 1), maxGap = i(m, "maxGap", 10), maxLen = i(m, "maxLen", 10);
                List<Object> l = new ArrayList<>(n);
                long at = 0;
                for (int k = 0; k < n; k++) {
                    at += r.nextInt(maxGap + 1);
                    long end = at + r.nextInt(maxLen + 1);
                    l.add(List.of(at, end));
                    at = end + 1;                       // never overlap the interval just emitted
                }
                return l;
            }
            case "nearPalindrome": {
                // A palindrome, then `flips` positions changed, then optional junk characters sprinkled in.
                int n = size(m, r);
                String alpha = (String) m.getOrDefault("alphabet", "abcdefghijklmnopqrstuvwxyz");
                char[] cs = new char[n];
                for (int k = 0; k < (n + 1) / 2; k++) {
                    char c = alpha.charAt(r.nextInt(alpha.length()));
                    cs[k] = c;
                    cs[n - 1 - k] = c;
                }
                for (int f = i(m, "flips", 0); f > 0 && n > 0; f--) cs[r.nextInt(n)] = alpha.charAt(r.nextInt(alpha.length()));
                String noise = (String) m.getOrDefault("noise", "");
                if (noise.isEmpty()) return new String(cs);
                StringBuilder sb = new StringBuilder(2 * n + 1);
                for (int k = 0; k <= n; k++) {
                    if (r.nextInt(3) == 0) sb.append(noise.charAt(r.nextInt(noise.length())));
                    if (k < n) sb.append(cs[k]);
                }
                return sb.toString();
            }
            case "subsequenceOf": {
                String src = (String) prev.get(i(m, "of", 0));
                int need = Math.min(i(m, "len", 0), src.length());
                StringBuilder sb = new StringBuilder(need);
                for (int k = 0; k < src.length() && need > 0; k++) {
                    if (r.nextInt(src.length() - k) < need) {    // uniform subset, left to right
                        sb.append(src.charAt(k));
                        need--;
                    }
                }
                if (sb.length() > 0 && r.nextDouble() < probability(m, "flip")) {
                    String alpha = (String) m.getOrDefault("alphabet", "abcdefghijklmnopqrstuvwxyz");
                    sb.setCharAt(r.nextInt(sb.length()), alpha.charAt(r.nextInt(alpha.length())));
                }
                return sb.toString();
            }
            case "insertBackspacePairs": {
                // "x#" means "type x, then backspace", so inserting such pairs leaves the typed result unchanged.
                // The positions are chosen in the original string, so no pair is ever inserted inside another one.
                String src = (String) prev.get(i(m, "of", 0));
                int count = i(m, "count", 0);
                String alpha = (String) m.getOrDefault("alphabet", "abcdefghijklmnopqrstuvwxyz");
                int[] at = new int[count];
                for (int k = 0; k < count; k++) at[k] = r.nextInt(src.length() + 1);
                Arrays.sort(at);
                StringBuilder sb = new StringBuilder(src.length() + 2 * count);
                int next = 0;
                for (int k = 0; k <= src.length(); k++) {
                    while (next < count && at[next] == k) {
                        sb.append(alpha.charAt(r.nextInt(alpha.length()))).append('#');
                        next++;
                    }
                    if (k < src.length()) sb.append(src.charAt(k));
                }
                if (sb.length() > 0 && r.nextDouble() < probability(m, "flip")) {
                    sb.setCharAt(r.nextInt(sb.length()), alpha.charAt(r.nextInt(alpha.length())));
                }
                return sb.toString();
            }
            case "choiceArray": {
                int n = size(m, r);
                List<Object> values = Json.arr(m.get("values"));
                List<Object> l = new ArrayList<>(n);
                for (int k = 0; k < n; k++) l.add(((Number) values.get(r.nextInt(values.size()))).longValue());
                return l;
            }
            case "wordArray": {
                int n = size(m, r);
                int lo = i(m, "minLen", 1), hi = i(m, "maxLen", lo);
                String alpha = (String) m.getOrDefault("alphabet", "abcdefghijklmnopqrstuvwxyz");
                List<Object> l = new ArrayList<>(n);
                for (int k = 0; k < n; k++) l.add(word(alpha, r.nextInt(lo, hi + 1), r));
                return l;
            }
            case "shuffleOf": {
                // A rearrangement of an earlier string argument, so anagram checks cannot shortcut on the length.
                List<Object> cs = new ArrayList<>();
                String src = (String) prev.get(i(m, "of", 0));
                for (int k = 0; k < src.length(); k++) cs.add(src.charAt(k));
                shuffle(cs, r);
                StringBuilder sb = new StringBuilder(cs.size());
                for (Object c : cs) sb.append((char) (Character) c);
                if (sb.length() > 0 && r.nextDouble() < probability(m, "flip")) {
                    String alpha = (String) m.getOrDefault("alphabet", "abcdefghijklmnopqrstuvwxyz");
                    sb.setCharAt(r.nextInt(sb.length()), alpha.charAt(r.nextInt(alpha.length())));
                }
                return sb.toString();
            }
            case "sentenceFor": {
                // One distinct word per distinct letter of an earlier pattern argument, so the pattern is followed exactly.
                String pattern = (String) prev.get(i(m, "of", 0));
                List<Object> words = new ArrayList<>(Json.arr(m.get("words")));
                shuffle(words, r);
                Map<Character, String> word = new HashMap<>();
                List<String> out = new ArrayList<>(pattern.length());
                for (int k = 0; k < pattern.length(); k++) {
                    char c = pattern.charAt(k);
                    String w = word.get(c);
                    if (w == null) {
                        if (word.size() >= words.size()) throw new IllegalArgumentException("sentenceFor: fewer words than letters in the pattern");
                        word.put(c, w = (String) words.get(word.size()));
                    }
                    out.add(w);
                }
                if (!out.isEmpty() && r.nextDouble() < probability(m, "flip")) {
                    out.set(r.nextInt(out.size()), (String) words.get(r.nextInt(words.size())));
                }
                return String.join(" ", out);
            }
            case "sentence": {
                // words joined by a single separator, with none at either end, as ONE string - what the
                // "reverse the words" problems take as a char[]. sentenceFor needs a pattern argument to copy; this
                // kind stands on its own, so it can be the only argument a method has. "separator": "." with a digit
                // alphabet gives a well-formed dotted version string, every part non-empty.
                int n = size(m, r);
                int lo = i(m, "minWord", 1), hi = i(m, "maxWord", lo);
                String alpha = (String) m.getOrDefault("alphabet", "abcdefghijklmnopqrstuvwxyz");
                char gap = ((String) m.getOrDefault("separator", " ")).charAt(0);
                StringBuilder sb = new StringBuilder(n + hi);
                while (sb.length() < n) {
                    if (sb.length() > 0) sb.append(gap);
                    sb.append(word(alpha, r.nextInt(lo, hi + 1), r));
                }
                sb.setLength(n);                                             // cut to the asked-for length, which
                while (sb.length() > 0 && sb.charAt(sb.length() - 1) == gap) // can leave a separator dangling
                    sb.setLength(sb.length() - 1);
                return sb.toString();
            }
            case "gridWithEqualLines": {
                // An n x n grid in which `copies` columns are copies of a row, so row/column matches actually exist.
                int n = i(m, "n", 1), copies = i(m, "copies", 0);
                List<List<Object>> g = new ArrayList<>(n);
                for (int a = 0; a < n; a++) {
                    List<Object> row = new ArrayList<>(n);
                    for (int b = 0; b < n; b++) row.add(between(r, i(m, "min", 0), i(m, "max", 0)));
                    g.add(row);
                }
                for (int k = 0; k < copies; k++) {
                    List<Object> source = List.copyOf(g.get(r.nextInt(n)));
                    int c = r.nextInt(n);
                    for (int a = 0; a < n; a++) g.get(a).set(c, source.get(a));
                }
                return new ArrayList<Object>(g);
            }
            case "intMatrix": {
                int rows = i(m, "rows", 1), cols = i(m, "cols", 1);
                List<Object> g = new ArrayList<>(rows);
                for (int a = 0; a < rows; a++) {
                    List<Object> row = new ArrayList<>(cols);
                    for (int b = 0; b < cols; b++) row.add(between(r, i(m, "min", 0), i(m, "max", 0)));
                    g.add(row);
                }
                return g;
            }
            case "string": {
                int n = size(m, r);
                String alpha = (String) m.getOrDefault("alphabet", "abcdefghijklmnopqrstuvwxyz");
                // "distinctNeighbours": true never repeats a character back to back, which is the worst case
                // for anything that stops early once it meets two neighbouring equals.
                boolean noRepeats = Boolean.TRUE.equals(m.get("distinctNeighbours"));
                if (noRepeats && alpha.length() < 2)
                    throw new IllegalArgumentException("string: distinctNeighbours needs at least two letters");
                StringBuilder sb = new StringBuilder(n);
                for (int k = 0; k < n; k++) {
                    char c = alpha.charAt(r.nextInt(alpha.length()));
                    while (noRepeats && k > 0 && c == sb.charAt(k - 1)) c = alpha.charAt(r.nextInt(alpha.length()));
                    sb.append(c);
                }
                if (Boolean.TRUE.equals(m.get("sorted"))) {                  // e.g. a sorted char[] to search
                    char[] cs = sb.toString().toCharArray();
                    Arrays.sort(cs);
                    return new String(cs);
                }
                return sb.toString();
            }
            case "ranges": {
                int len = lengthOf(prev.get(i(m, "of", 0))), q = i(m, "q", 1);
                List<Object> l = new ArrayList<>(q);
                boolean wide = Boolean.TRUE.equals(m.get("wide"));
                for (int k = 0; k < q; k++) {
                    int a = wide ? r.nextInt(Math.max(1, len / 10)) : r.nextInt(len);
                    int b = wide ? len - 1 - r.nextInt(Math.max(1, len / 10)) : r.nextInt(len);
                    l.add(List.of((long) Math.min(a, b), (long) Math.max(a, b)));
                }
                return l;
            }
            case "rowRanges": {
                // [row, c1, c2] with c1 <= c2: one segment of one row, for the "a 1D prefix per row" problems
                List<?> rowGrid = (List<?>) prev.get(i(m, "of", 0));
                int gridRows = rowGrid.size(), gridCols = lengthOf(rowGrid.get(0)), rowQ = i(m, "q", 1);
                List<Object> rowOut = new ArrayList<>(rowQ);
                boolean rowWide = Boolean.TRUE.equals(m.get("wide"));
                for (int k = 0; k < rowQ; k++) {
                    int c1 = rowWide ? r.nextInt(Math.max(1, gridCols / 10)) : r.nextInt(gridCols);
                    int c2 = rowWide ? gridCols - 1 - r.nextInt(Math.max(1, gridCols / 10)) : r.nextInt(gridCols);
                    rowOut.add(List.of((long) r.nextInt(gridRows), (long) Math.min(c1, c2), (long) Math.max(c1, c2)));
                }
                return rowOut;
            }
            case "rectUpdates": {
                // [r1, c1, r2, c2, v] over an explicit rows x cols grid, for 2D difference arrays, which have
                // no grid argument to measure.
                int upRows = i(m, "rows", 1), upCols = i(m, "cols", 1), upQ = i(m, "q", 1);
                boolean upWide = Boolean.TRUE.equals(m.get("wide"));
                List<Object> upOut = new ArrayList<>(upQ);
                for (int k = 0; k < upQ; k++) {
                    int r1 = upWide ? r.nextInt(Math.max(1, upRows / 10)) : r.nextInt(upRows);
                    int r2 = upWide ? upRows - 1 - r.nextInt(Math.max(1, upRows / 10)) : r.nextInt(upRows);
                    int c1 = upWide ? r.nextInt(Math.max(1, upCols / 10)) : r.nextInt(upCols);
                    int c2 = upWide ? upCols - 1 - r.nextInt(Math.max(1, upCols / 10)) : r.nextInt(upCols);
                    upOut.add(List.of((long) Math.min(r1, r2), (long) Math.min(c1, c2), (long) Math.max(r1, r2),
                            (long) Math.max(c1, c2), between(r, i(m, "min", 0), i(m, "max", 0))));
                }
                return upOut;
            }
            case "rects": {
                List<?> grid = (List<?>) prev.get(i(m, "of", 0));
                // lengthOf, so a grid whose rows are strings (a char[][] from wordArray) works too
                int rows = grid.size(), cols = lengthOf(grid.get(0)), q = i(m, "q", 1);
                List<Object> l = new ArrayList<>(q);
                boolean wide = Boolean.TRUE.equals(m.get("wide"));
                for (int k = 0; k < q; k++) {
                    int r1 = wide ? r.nextInt(Math.max(1, rows / 10)) : r.nextInt(rows), r2 = wide ? rows - 1 - r.nextInt(Math.max(1, rows / 10)) : r.nextInt(rows);
                    int c1 = wide ? r.nextInt(Math.max(1, cols / 10)) : r.nextInt(cols), c2 = wide ? cols - 1 - r.nextInt(Math.max(1, cols / 10)) : r.nextInt(cols);
                    l.add(List.of((long) Math.min(r1, r2), (long) Math.min(c1, c2), (long) Math.max(r1, r2), (long) Math.max(c1, c2)));
                }
                return l;
            }
            case "updates": {
                int n = lengthOf(prev.get(i(m, "of", 0))), q = i(m, "q", 1);
                List<Object> l = new ArrayList<>(q);
                boolean wide = Boolean.TRUE.equals(m.get("wide"));
                for (int k = 0; k < q; k++) {
                    int a = wide ? r.nextInt(Math.max(1, n / 10)) : r.nextInt(n), b = wide ? n - 1 - r.nextInt(Math.max(1, n / 10)) : r.nextInt(n);
                    l.add(List.of((long) Math.min(a, b), (long) Math.max(a, b), between(r, i(m, "min", 0), i(m, "max", 0))));
                }
                return l;
            }
            case "meetings": {
                // [start, end] pairs whose starts strictly increase, so they are all different, and whose lengths
                // may run well past the next start, which is what makes rooms pile up.
                int q = i(m, "q", 1), maxGap = Math.max(1, i(m, "maxGap", 1));
                int minLen = Math.max(1, i(m, "minLen", 1)), maxLen = Math.max(minLen, i(m, "maxLen", 10));
                List<Object> l = new ArrayList<>(q);
                long at = 0;
                for (int k = 0; k < q; k++) {
                    at += 1 + r.nextInt(maxGap);
                    l.add(List.of(at, at + minLen + r.nextInt(maxLen - minLen + 1)));
                }
                return l;
            }
            case "intervals": {
                int q = i(m, "q", 1), maxT = i(m, "maxTime", 100);
                List<Object> l = new ArrayList<>(q);
                for (int k = 0; k < q; k++) {
                    int a = r.nextInt(maxT), len = 1 + r.nextInt(Math.max(1, i(m, "maxLen", maxT)));
                    l.add(List.of((long) a, (long) Math.min(maxT, a + len)));
                }
                return l;
            }
            case "trips": {
                int q = i(m, "q", 1), maxLoc = i(m, "maxLoc", 100), maxC = i(m, "maxCount", 10);
                List<Object> l = new ArrayList<>(q);
                for (int k = 0; k < q; k++) {
                    int a = r.nextInt(maxLoc), b = a + 1 + r.nextInt(Math.max(1, maxLoc - a));
                    l.add(List.of(between(r, 1, maxC), (long) a, (long) Math.min(b, maxLoc)));
                }
                return l;
            }
            default: throw new IllegalArgumentException("Unknown generator kind: " + kind);
        }
    }
}
