import java.util.*;

class Solution {
    public long bestTwoWindows(int[] nums, int k) {
        int n = nums.length;
        long[] block = new long[n - k + 1];
        long sum = 0;
        for (int i = 0; i < n; i++) {
            sum += nums[i];
            if (i >= k) sum -= nums[i - k];
            if (i >= k - 1) block[i - k + 1] = sum;
        }
        long bestEarlier = Long.MIN_VALUE, best = Long.MIN_VALUE;
        for (int start = k; start < block.length; start++) {
            bestEarlier = Math.max(bestEarlier, block[start - k]);   // any block finishing before this one starts
            best = Math.max(best, bestEarlier + block[start]);
        }
        return best;
    }
}
