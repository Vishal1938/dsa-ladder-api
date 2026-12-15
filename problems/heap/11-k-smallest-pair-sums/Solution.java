import java.util.*;

class Solution {
    public List<List<Integer>> kSmallestPairs(int[] a, int[] b, int k) {
        PriorityQueue<int[]> heap = new PriorityQueue<>((p, q) -> {
            long sp = (long) a[p[0]] + b[p[1]], sq = (long) a[q[0]] + b[q[1]];
            if (sp != sq) return Long.compare(sp, sq);
            if (p[0] != q[0]) return Integer.compare(p[0], q[0]);
            return Integer.compare(p[1], q[1]);
        });
        for (int i = 0; i < a.length && i < k; i++) heap.add(new int[]{i, 0});   // past k, no a can start a pair
        List<List<Integer>> out = new ArrayList<>();
        while (out.size() < k && !heap.isEmpty()) {
            int[] at = heap.poll();
            out.add(List.of(a[at[0]], b[at[1]]));
            if (at[1] + 1 < b.length) heap.add(new int[]{at[0], at[1] + 1});
        }
        return out;
    }
}
