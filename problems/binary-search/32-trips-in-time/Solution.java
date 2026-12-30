import java.util.*;

class Solution {
    public long minTimeForTrips(int[] tripTimes, long trips) {
        long fastest = Integer.MAX_VALUE;
        for (int t : tripTimes) fastest = Math.min(fastest, t);
        long lo = 1, hi = fastest * trips;                      // the quickest bus alone could manage it by then
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            if (done(tripTimes, mid, trips)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private boolean done(int[] tripTimes, long minutes, long trips) {
        long total = 0;
        for (int t : tripTimes) {
            total += minutes / t;
            if (total >= trips) return true;                    // stop before the sum can run away
        }
        return false;
    }
}
