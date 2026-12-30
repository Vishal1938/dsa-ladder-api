import java.util.*;

class Solution {
    public int[][] firstAndLast(int[] sorted, int[] targets) {
        int[][] out = new int[targets.length][];
        for (int q = 0; q < targets.length; q++) {
            int first = lowerBound(sorted, targets[q]);
            int past = lowerBound(sorted, targets[q] + 1);
            out[q] = first < past ? new int[]{first, past - 1} : new int[]{-1, -1};
        }
        return out;
    }

    private int lowerBound(int[] sorted, long target) {
        int lo = 0, hi = sorted.length;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (sorted[mid] < target) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }
}
