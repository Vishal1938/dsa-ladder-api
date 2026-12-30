import java.util.*;

class Solution {
    public int longestZigzag(int[] nums) {
        int n = nums.length, best = 1, run = 1;
        for (int i = 1; i < n; i++) {
            int now = Integer.compare(nums[i], nums[i - 1]);
            if (now == 0) run = 1;                                  // equal neighbours break it outright
            else if (i >= 2 && Integer.compare(nums[i - 1], nums[i - 2]) == -now) run++;
            else run = 2;                                            // a fresh pair is a run of two
            best = Math.max(best, run);
        }
        return best;
    }
}
