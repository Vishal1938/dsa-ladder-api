import java.util.*;

class Solution {
    public int maxAtIndex(int n, int index, long maxSum) {
        long lo = 1, hi = maxSum;                               // the chosen tower cannot beat the whole budget
        while (lo < hi) {
            long mid = lo + (hi - lo + 1) / 2;                  // round up, or lo = mid would not move
            if (blocks(mid, index) + blocks(mid, n - 1 - index) + mid <= maxSum) lo = mid;
            else hi = mid - 1;
        }
        return (int) lo;
    }

    // the cheapest total over `arms` towers running away from a tower of height `peak`
    private long blocks(long peak, long arms) {
        if (arms <= 0) return 0;
        if (peak > arms) {
            long top = peak - 1, bottom = peak - arms;          // a full slope, never reaching the minimum
            return (top + bottom) * arms / 2;
        }
        long slope = (peak - 1) * peak / 2;                     // peak - 1 down to 1,
        return slope + (arms - (peak - 1));                     // then every remaining tower sits at one
    }
}
