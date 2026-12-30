import java.util.*;

class Solution {
    public long countBoundedMax(int[] nums, int lo, int hi) {
        long total = 0;
        for (int start = 0; start < nums.length; start++) {
            int largest = Integer.MIN_VALUE;
            for (int end = start; end < nums.length; end++) {
                largest = Math.max(largest, nums[end]);
                if (largest >= lo && largest <= hi) total++;
            }
        }
        return total;
    }
}
