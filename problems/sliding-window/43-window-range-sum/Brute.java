import java.util.*;

class Solution {
    public long sumOfWindowRanges(int[] nums, int k) {
        long total = 0;
        for (int start = 0; start + k <= nums.length; start++) {     // measure each window from scratch
            int high = nums[start], low = nums[start];
            for (int t = 0; t < k; t++) {
                high = Math.max(high, nums[start + t]);
                low = Math.min(low, nums[start + t]);
            }
            total += (long) high - low;
        }
        return total;
    }
}
