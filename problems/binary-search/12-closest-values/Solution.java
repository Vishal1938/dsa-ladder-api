import java.util.*;

class Solution {
    public int[] closestValues(int[] sorted, int[] queries) {
        int[] out = new int[queries.length];
        for (int q = 0; q < queries.length; q++) {
            int want = queries[q];
            int lo = 0, hi = sorted.length;
            while (lo < hi) {                                   // the first index at or above the request
                int mid = lo + (hi - lo) / 2;
                if (sorted[mid] >= want) hi = mid;
                else lo = mid + 1;
            }
            if (lo == 0) out[q] = sorted[0];
            else if (lo == sorted.length) out[q] = sorted[sorted.length - 1];
            else {
                long below = (long) want - sorted[lo - 1], above = (long) sorted[lo] - want;
                out[q] = below <= above ? sorted[lo - 1] : sorted[lo];   // a tie takes the smaller side
            }
        }
        return out;
    }
}
