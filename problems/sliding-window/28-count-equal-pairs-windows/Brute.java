import java.util.*;

class Solution {
    public long countWithKEqualPairs(int[] nums, long k) {
        long total = 0;
        for (int start = 0; start < nums.length; start++) {
            Map<Integer, Integer> count = new HashMap<>();          // rebuilt for every run
            long pairs = 0;
            for (int end = start; end < nums.length; end++) {
                pairs += count.merge(nums[end], 1, Integer::sum) - 1;
                if (pairs >= k) total++;
            }
        }
        return total;
    }
}
