import java.util.*;

class Solution {
    public long fullRows(long coins) {
        long lo = 0, hi = 2000000000L;                          // two billion rows already needs 2 * 10^18
        while (lo < hi) {
            long mid = lo + (hi - lo + 1) / 2;                  // round up, or lo = mid would not move
            if (mid * (mid + 1) / 2 <= coins) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }
}
