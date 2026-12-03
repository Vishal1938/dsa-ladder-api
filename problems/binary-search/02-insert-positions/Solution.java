import java.util.*;

class Solution {
    public int[] insertPositions(int[] sorted, int[] targets) {
        int[] out = new int[targets.length];
        for (int q = 0; q < targets.length; q++) out[q] = lowerBound(sorted, targets[q]);
        return out;
    }

    /** First index whose value is >= target, or sorted.length if there is none. */
    private int lowerBound(int[] sorted, int target) {
        int lo = 0, hi = sorted.length;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (sorted[mid] < target) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }
}
