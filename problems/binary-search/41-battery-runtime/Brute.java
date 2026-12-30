import java.util.*;

class Solution {
    public long maxRunTime(int n, int[] batteries) {
        long total = 0;
        for (int b : batteries) total += b;
        for (long minutes = 0; ; minutes++) {       // step the target up one minute at a time
            long usable = 0;
            for (int b : batteries) usable += Math.min(b, minutes + 1);
            if (usable < n * (minutes + 1)) return minutes;
        }
    }
}
