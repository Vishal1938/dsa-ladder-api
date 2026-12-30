import java.util.*;

class Solution {
    public int maxFrequency(int[] nums, long ops) {
        Arrays.sort(nums);
        int best = 1;
        for (int left = 0; left < nums.length; left++) {
            long sum = 0;
            for (int r = left; r < nums.length; r++) {       // price every run from scratch
                sum += nums[r];
                if ((long) nums[r] * (r - left + 1) - sum <= ops) best = Math.max(best, r - left + 1);
            }
        }
        return best;
    }
}
