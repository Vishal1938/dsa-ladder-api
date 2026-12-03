import java.util.*;

class Solution {
    public int minCapacity(int[] weights, int days) {
        int lo = 0;
        long total = 0;
        for (int w : weights) {
            lo = Math.max(lo, w);                   // must at least carry the heaviest parcel
            total += w;
        }
        long hi = total;
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            if (daysNeeded(weights, mid) <= days) hi = mid;
            else lo = (int) mid + 1;
        }
        return lo;
    }

    private int daysNeeded(int[] weights, long capacity) {
        int used = 1;
        long load = 0;
        for (int w : weights) {
            if (load + w > capacity) { used++; load = 0; }
            load += w;
        }
        return used;
    }
}
