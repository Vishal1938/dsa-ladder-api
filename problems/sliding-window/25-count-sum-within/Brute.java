import java.util.*;

class Solution {
    public long countSumWithin(int[] nums, long k) {
        long total = 0;
        for (int start = 0; start < nums.length; start++) {
            long sum = 0;
            for (int end = start; end < nums.length; end++) {
                sum += nums[end];
                if (sum <= k) total++;
            }
        }
        return total;
    }
}
