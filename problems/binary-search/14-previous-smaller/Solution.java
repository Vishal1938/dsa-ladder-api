import java.util.*;

class Solution {
    public int[] prevSmaller(int[] sorted, int[] queries) {
        int[] out = new int[queries.length];
        for (int q = 0; q < queries.length; q++) {
            int lo = 0, hi = sorted.length;
            while (lo < hi) {                                   // the first index NOT strictly below it
                int mid = lo + (hi - lo) / 2;
                if (sorted[mid] >= queries[q]) hi = mid;
                else lo = mid + 1;
            }
            out[q] = lo - 1;                                     // so the one before it is the last below
        }
        return out;
    }
}
