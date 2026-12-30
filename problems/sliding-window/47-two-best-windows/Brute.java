import java.util.*;

class Solution {
    public long bestTwoWindows(int[] nums, int k) {
        int n = nums.length;
        long[] block = new long[n - k + 1];
        for (int start = 0; start + k <= n; start++) {               // total each block the long way
            long sum = 0;
            for (int t = 0; t < k; t++) sum += nums[start + t];
            block[start] = sum;
        }
        long best = Long.MIN_VALUE;
        for (int i = 0; i < block.length; i++)                       // then try every pair of blocks
            for (int j = i + k; j < block.length; j++)
                best = Math.max(best, block[i] + block[j]);
        return best;
    }
}
