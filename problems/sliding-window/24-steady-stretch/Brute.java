import java.util.*;

class Solution {
    public int longestWithinLimit(int[] nums, int limit) {
        int best = 0;
        for (int i = 0; i < nums.length; i++) {
            int top = nums[i], bottom = nums[i];
            for (int j = i; j < nums.length; j++) {
                top = Math.max(top, nums[j]);
                bottom = Math.min(bottom, nums[j]);
                if ((long) top - bottom > limit) break;
                best = Math.max(best, j - i + 1);
            }
        }
        return best;
    }
}
