import java.util.*;

class Solution {
    public int minDays(int[] bloomDay, int m, int k) {
        if ((long) m * k > bloomDay.length) return -1;
        int lo = 1, hi = 1;
        for (int d : bloomDay) hi = Math.max(hi, d);
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (bouquets(bloomDay, mid, k) >= m) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private long bouquets(int[] bloomDay, int day, int k) {
        long made = 0;
        int run = 0;
        for (int d : bloomDay) {
            if (d <= day) {
                if (++run == k) { made++; run = 0; }
            } else run = 0;
        }
        return made;
    }
}
