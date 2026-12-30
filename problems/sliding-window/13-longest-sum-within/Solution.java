import java.util.*;

class Solution {
    public int longestSumWithin(int[] nums, long limit) {
        long sum = 0;
        int left = 0, best = 0;
        for (int r = 0; r < nums.length; r++) {
            sum += nums[r];
            while (sum > limit) sum -= nums[left++];           // weights are never negative, so this settles it
            best = Math.max(best, r - left + 1);
        }
        return best;
    }
}
