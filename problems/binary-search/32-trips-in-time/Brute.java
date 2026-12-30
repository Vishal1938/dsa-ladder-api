import java.util.*;

class Solution {
    public long minTimeForTrips(int[] tripTimes, long trips) {
        for (long minutes = 1; ; minutes++) {                   // try every minute in turn
            long total = 0;
            for (int t : tripTimes) total += minutes / t;
            if (total >= trips) return minutes;
        }
    }
}
