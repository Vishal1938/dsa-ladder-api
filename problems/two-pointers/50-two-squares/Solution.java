import java.util.*;

class Solution {
    public boolean isTwoSquares(long c) {
        long low = 0, high = integerSqrt(c);
        while (low <= high) {
            long sum = low * low + high * high;
            if (sum == c) return true;
            if (sum < c) low++;
            else high--;
        }
        return false;
    }

    private long integerSqrt(long c) {
        long r = (long) Math.sqrt((double) c);                    // a double is only a starting guess,
        while (r > 0 && r * r > c) r--;                           // so it gets corrected both ways by hand
        while ((r + 1) * (r + 1) <= c) r++;
        return r;
    }
}
