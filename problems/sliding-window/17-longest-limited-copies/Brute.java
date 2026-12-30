import java.util.*;

class Solution {
    public int longestLimitedCopies(int[] nums, int k) {
        int best = 0;
        for (int start = 0; start < nums.length; start++) {    // tally every run again from scratch
            Map<Integer, Integer> count = new HashMap<>();
            for (int end = start; end < nums.length; end++) {
                count.merge(nums[end], 1, Integer::sum);
                if (count.get(nums[end]) > k) break;
                best = Math.max(best, end - start + 1);
            }
        }
        return best;
    }
}
