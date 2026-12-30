import java.util.*;

class Solution {
    public int longestLimitedCopies(int[] nums, int k) {
        Map<Integer, Integer> count = new HashMap<>();
        int left = 0, best = 0;
        for (int r = 0; r < nums.length; r++) {
            count.merge(nums[r], 1, Integer::sum);
            // only the id just added can have gone over, so that is the only one worth testing
            while (count.get(nums[r]) > k) count.merge(nums[left++], -1, Integer::sum);
            best = Math.max(best, r - left + 1);
        }
        return best;
    }
}
