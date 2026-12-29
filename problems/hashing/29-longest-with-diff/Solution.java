import java.util.*;

class Solution {
    public int longestWithDiff(int[] nums, int d) {
        Map<Long, Integer> best = new HashMap<>();
        int longest = 0;
        for (int value : nums) {
            long x = value;
            int here = best.getOrDefault(x - d, 0) + 1;          // carry on from whatever ended at x - d
            best.put(x, here);
            longest = Math.max(longest, here);
        }
        return longest;
    }
}
