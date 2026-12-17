import java.util.*;

class Solution {
    public int longestZeroSum(int[] nums) {
        Map<Long, Integer> firstAt = new HashMap<>();
        firstAt.put(0L, -1);                                 // the empty prefix sits before position 0
        long sum = 0;
        int best = 0;
        for (int i = 0; i < nums.length; i++) {
            sum += nums[i];
            Integer seen = firstAt.get(sum);
            if (seen == null) firstAt.put(sum, i);
            else best = Math.max(best, i - seen);
        }
        return best;
    }
}
