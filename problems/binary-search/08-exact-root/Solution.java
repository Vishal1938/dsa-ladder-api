import java.util.*;

class Solution {
    public long exactRoot(long x, int k) {
        long lo = 1, hi = 1000000000L;                          // even a square root cannot pass this
        while (lo <= hi) {
            long mid = lo + (hi - lo) / 2;
            int cmp = comparePower(mid, k, x);
            if (cmp == 0) return mid;
            if (cmp < 0) lo = mid + 1;
            else hi = mid - 1;
        }
        return -1;
    }

    // -1, 0 or 1 as m^k is below, equal to or above x, giving up the moment it passes x
    private int comparePower(long m, int k, long x) {
        long raised = 1;
        for (int i = 0; i < k; i++) {
            if (raised > x / m) return 1;                       // raised * m would overshoot
            raised *= m;
            if (raised > x) return 1;
        }
        return raised == x ? 0 : -1;
    }
}
