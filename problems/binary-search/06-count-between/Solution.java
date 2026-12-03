import java.util.*;

class Solution {
    public int[] countBetween(int[] sorted, int[][] queries) {
        int[] out = new int[queries.length];
        for (int q = 0; q < queries.length; q++)
            out[q] = lowerBound(sorted, (long) queries[q][1] + 1) - lowerBound(sorted, queries[q][0]);
        return out;
    }

    private int lowerBound(int[] sorted, long bound) {
        int lo = 0, hi = sorted.length;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (sorted[mid] < bound) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }
}
