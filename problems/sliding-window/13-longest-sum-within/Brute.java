import java.util.*;

class Solution {
    public int longestSumWithin(int[] nums, long limit) {
        int best = 0;
        for (int start = 0; start < nums.length; start++) {    // total every run again from scratch
            long sum = 0;
            for (int end = start; end < nums.length; end++) {
                sum += nums[end];
                if (sum <= limit) best = Math.max(best, end - start + 1);
            }
        }
        return best;
    }
}
