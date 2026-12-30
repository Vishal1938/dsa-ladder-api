import java.util.*;

class Solution {
    public long repairTime(int[] ranks, long cars) {
        for (long minutes = 1; ; minutes++) {                   // try every minute in turn
            long total = 0;
            for (int r : ranks) {
                long c = 0;
                while ((c + 1) * (c + 1) * r <= minutes) c++;   // count the cars up one at a time
                total += c;
            }
            if (total >= cars) return minutes;
        }
    }
}
