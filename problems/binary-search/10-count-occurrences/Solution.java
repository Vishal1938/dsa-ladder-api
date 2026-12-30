import java.util.*;

class Solution {
    public int[] countOccurrences(int[] sorted, int[] targets) {
        int[] out = new int[targets.length];
        for (int q = 0; q < targets.length; q++)
            // the first index past the title, less the first index holding it
            out[q] = bound(sorted, targets[q] + 1) - bound(sorted, targets[q]);
        return out;
    }

    // the first index whose value is at least want
    private int bound(int[] sorted, long want) {
        int lo = 0, hi = sorted.length;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (sorted[mid] >= want) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
}
