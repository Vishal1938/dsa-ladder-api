import java.util.*;

class Solution {
    public double maxAverage(int[] nums, int k) {
        long sum = 0;
        for (int i = 0; i < k; i++) sum += nums[i];
        long best = sum;
        for (int r = k; r < nums.length; r++) {
            sum += nums[r] - nums[r - k];           // one value in, one value out
            best = Math.max(best, sum);
        }
        return (double) best / k;
    }
}
