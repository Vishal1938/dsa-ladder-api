import java.util.*;

class Solution {
    public long countSumBetween(int[] nums, long lo, long hi) {
        long total = 0;
        for (int start = 0; start < nums.length; start++) {
            long sum = 0;
            for (int end = start; end < nums.length; end++) {
                sum += nums[end];
                if (sum >= lo && sum <= hi) total++;
            }
        }
        return total;
    }
}
