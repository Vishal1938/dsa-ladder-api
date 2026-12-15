import java.util.*;

class Solution {
    public String longestHappy(int a, int b, int c) {
        // most left first, and on a tie the earlier kind
        PriorityQueue<int[]> heap = new PriorityQueue<>((p, q) -> p[1] != q[1] ? q[1] - p[1] : p[0] - q[0]);
        if (a > 0) heap.add(new int[]{0, a});
        if (b > 0) heap.add(new int[]{1, b});
        if (c > 0) heap.add(new int[]{2, c});
        StringBuilder out = new StringBuilder();
        while (!heap.isEmpty()) {
            int[] best = heap.poll();
            if (!wouldTriple(out, best[0])) {
                out.append((char) ('a' + best[0]));
                if (--best[1] > 0) heap.add(best);
                continue;
            }
            if (heap.isEmpty()) break;                           // nothing else can follow, so the row ends
            int[] second = heap.poll();
            out.append((char) ('a' + second[0]));
            if (--second[1] > 0) heap.add(second);
            heap.add(best);
        }
        return out.toString();
    }

    private boolean wouldTriple(StringBuilder out, int kind) {
        int len = out.length();
        return len >= 2 && out.charAt(len - 1) == (char) ('a' + kind) && out.charAt(len - 2) == (char) ('a' + kind);
    }
}
