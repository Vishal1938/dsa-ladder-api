import java.util.*;

class Solution {
    public boolean isTwoSquares(long c) {
        for (long a = 0; a * a <= c; a++) {                       // try every first square and search for the other
            long rest = c - a * a;
            long lo = 0, hi = 2000000000L;
            while (lo <= hi) {                                    // binary search for an exact square root
                long mid = (lo + hi) >>> 1;
                long square = mid * mid;
                if (square == rest) return true;
                if (square < rest) lo = mid + 1;
                else hi = mid - 1;
            }
        }
        return false;
    }
}
