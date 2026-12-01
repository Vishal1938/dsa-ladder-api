import java.util.*;

class Solution {
    public long maxUniqueSum(int[] nums) {
        long best = 0;
        for (int i = 0; i < nums.length; i++) {
            Set<Integer> seen = new HashSet<>();
            long sum = 0;
            for (int j = i; j < nums.length; j++) {
                if (!seen.add(nums[j])) break;
                sum += nums[j];
                best = Math.max(best, sum);
            }
        }
        return best;
    }
}
