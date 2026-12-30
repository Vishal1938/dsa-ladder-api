import java.util.*;

class Solution {
    public long bestDistinctWindow(int[] nums, int k) {
        long best = 0;
        for (int start = 0; start + k <= nums.length; start++) {
            Set<Integer> seen = new HashSet<>();                // checked and totalled again for every run
            long sum = 0;
            for (int t = 0; t < k; t++) {
                seen.add(nums[start + t]);
                sum += nums[start + t];
            }
            if (seen.size() == k) best = Math.max(best, sum);
        }
        return best;
    }
}
