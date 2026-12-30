import java.util.*;

class Solution {
    public long bestJumpScore(int[] nums, int k) {
        int n = nums.length;
        long[] best = new long[n];
        best[0] = nums[0];
        for (int i = 1; i < n; i++) {                          // look back over every square you could come from
            long from = Long.MIN_VALUE;
            for (int j = Math.max(0, i - k); j < i; j++) from = Math.max(from, best[j]);
            best[i] = nums[i] + from;
        }
        return best[n - 1];
    }
}
