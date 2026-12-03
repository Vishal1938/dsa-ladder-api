import java.util.*;

class Solution {
    public int minDays(int[] bloomDay, int m, int k) {
        if ((long) m * k > bloomDay.length) return -1;
        int last = 1;
        for (int d : bloomDay) last = Math.max(last, d);
        for (int day = 1; day <= last; day++) {     // wait one day at a time
            long made = 0;
            int run = 0;
            for (int d : bloomDay) {
                if (d <= day) {
                    if (++run == k) { made++; run = 0; }
                } else run = 0;
            }
            if (made >= m) return day;
        }
        return -1;
    }
}
