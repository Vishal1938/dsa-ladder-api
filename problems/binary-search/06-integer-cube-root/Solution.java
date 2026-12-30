import java.util.*;

class Solution {
    public long floorCbrt(long x) {
        long lo = 0, hi = 1000000;                              // a million cubed is exactly 10^18
        while (lo < hi) {
            long mid = lo + (hi - lo + 1) / 2;                  // round up, or lo = mid would not move
            if (mid * mid * mid <= x) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }
}
