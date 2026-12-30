import java.util.*;

class Solution {
    public long countSteady(int[] nums, int limit) {
        long total = 0;
        for (int start = 0; start < nums.length; start++) {
            int high = nums[start], low = nums[start];
            for (int end = start; end < nums.length; end++) {
                high = Math.max(high, nums[end]);
                low = Math.min(low, nums[end]);
                if ((long) high - low <= limit) total++;
                else break;
            }
        }
        return total;
    }
}
