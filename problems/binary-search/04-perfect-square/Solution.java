import java.util.*;

class Solution {
    public boolean isPerfectSquare(long x) {
        long lo = 0, hi = x;
        while (lo < hi) {
            long mid = lo + (hi - lo + 1) / 2;
            if (mid <= x / mid) lo = mid;
            else hi = mid - 1;
        }
        return lo * lo == x;                        // lo is at most 10^9, so this cannot overflow
    }
}
