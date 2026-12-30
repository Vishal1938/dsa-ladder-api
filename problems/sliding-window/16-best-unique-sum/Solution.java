import java.util.*;

class Solution {
    public long maxUniqueSum(int[] nums) {
        Map<Integer, Integer> lastAt = new HashMap<>();
        long sum = 0, best = 0;
        int left = 0;
        for (int r = 0; r < nums.length; r++) {
            Integer prev = lastAt.get(nums[r]);
            if (prev != null)
                while (left <= prev) sum -= nums[left++];   // drop everything up to the old copy
            sum += nums[r];
            lastAt.put(nums[r], r);
            best = Math.max(best, sum);
        }
        return best;
    }
}
