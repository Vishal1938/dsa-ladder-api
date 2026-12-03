import java.util.*;

class Solution {
    public int smallestDivisor(int[] nums, int threshold) {
        int lo = 1, hi = 1;
        for (int x : nums) hi = Math.max(hi, x);
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (batches(nums, mid) <= threshold) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private long batches(int[] nums, int divisor) {
        long total = 0;
        for (int x : nums) total += (x + divisor - 1L) / divisor;
        return total;
    }
}
