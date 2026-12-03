import java.util.*;

class Solution {
    public long maxRunTime(int n, int[] batteries) {
        long total = 0;
        for (int b : batteries) total += b;
        long lo = 0, hi = total / n;
        while (lo < hi) {
            long mid = lo + (hi - lo + 1) / 2;      // round up, we want the largest that works
            if (enough(batteries, n, mid)) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }

    private boolean enough(int[] batteries, int n, long minutes) {
        long usable = 0;
        for (int b : batteries) {
            usable += Math.min(b, minutes);         // charge beyond `minutes` cannot be used by one device
            if (usable >= n * minutes) return true;
        }
        return usable >= n * minutes;
    }
}
