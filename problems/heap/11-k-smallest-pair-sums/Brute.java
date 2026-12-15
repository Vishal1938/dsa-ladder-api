import java.util.*;

class Solution {
    public List<List<Integer>> kSmallestPairs(int[] a, int[] b, int k) {
        List<int[]> best = new ArrayList<>();                    // every pair considered, the k best kept in order
        for (int i = 0; i < a.length; i++)
            for (int j = 0; j < b.length; j++) {
                int at = 0;
                while (at < best.size() && !before(a, b, i, j, best.get(at))) at++;
                if (at >= k) continue;
                best.add(at, new int[]{i, j});
                if (best.size() > k) best.remove(best.size() - 1);
            }
        List<List<Integer>> out = new ArrayList<>();
        for (int[] pair : best) out.add(List.of(a[pair[0]], b[pair[1]]));
        return out;
    }

    /** Does the pair (i, j) come before pair q under (sum, position in a, position in b)? */
    private boolean before(int[] a, int[] b, int i, int j, int[] q) {
        long mine = (long) a[i] + b[j], theirs = (long) a[q[0]] + b[q[1]];
        if (mine != theirs) return mine < theirs;
        if (i != q[0]) return i < q[0];
        return j < q[1];
    }
}
