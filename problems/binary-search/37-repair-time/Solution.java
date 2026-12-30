import java.util.*;

class Solution {
    public long repairTime(int[] ranks, long cars) {
        long quickest = 100;
        for (int r : ranks) quickest = Math.min(quickest, r);
        long lo = 1, hi = quickest * cars * cars;               // the best mechanic doing all of them alone
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            if (enough(ranks, mid, cars)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private boolean enough(int[] ranks, long minutes, long cars) {
        long total = 0;
        for (int r : ranks) {
            total += integerSqrt(minutes / r);                  // r * c * c <= minutes, so c <= sqrt(T / r)
            if (total >= cars) return true;
        }
        return false;
    }

    private long integerSqrt(long v) {
        long root = (long) Math.sqrt((double) v);               // a double is only the opening guess,
        while (root > 0 && root * root > v) root--;             // so it is corrected both ways by hand
        while ((root + 1) * (root + 1) <= v) root++;
        return root;
    }
}
