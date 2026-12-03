import java.util.*;

class Solution {
    public int splitMinLargest(int[] nums, int k) {
        int lo = 0;
        long total = 0;
        for (int x : nums) {
            lo = Math.max(lo, x);
            total += x;
        }
        long hi = total;
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            if (partsNeeded(nums, mid) <= k) hi = mid;
            else lo = (int) mid + 1;
        }
        return lo;
    }

    private int partsNeeded(int[] nums, long limit) {
        int parts = 1;
        long load = 0;
        for (int x : nums) {
            if (load + x > limit) { parts++; load = 0; }
            load += x;
        }
        return parts;
    }
}
