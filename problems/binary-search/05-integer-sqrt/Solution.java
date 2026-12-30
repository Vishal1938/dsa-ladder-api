import java.util.*;

class Solution {
    public long floorSqrt(long x) {
        long lo = 0, hi = x;
        while (lo < hi) {
            long mid = lo + (hi - lo + 1) / 2;      // round up, because we want the largest that works
            if (mid <= x / mid) lo = mid;           // the same test as mid * mid <= x, without overflowing
            else hi = mid - 1;
        }
        return lo;
    }
}
