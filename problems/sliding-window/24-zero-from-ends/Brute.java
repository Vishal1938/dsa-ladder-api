import java.util.*;

class Solution {
    public int minOpsFromEnds(int[] nums, int x) {
        int n = nums.length, best = -1;
        long[] prefix = new long[n + 1];
        for (int i = 0; i < n; i++) prefix[i + 1] = prefix[i] + nums[i];
        for (int front = 0; front <= n; front++)
            for (int back = 0; front + back <= n; back++) {
                long removed = prefix[front] + (prefix[n] - prefix[n - back]);
                if (removed == x && (best < 0 || front + back < best)) best = front + back;
            }
        return best;
    }
}
