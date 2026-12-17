import java.util.*;

class Solution {
    public long minSplitDiff(int[] nums) {
        long[] prefix = new long[nums.length + 1];           // both sides read off two full arrays instead
        long[] suffix = new long[nums.length + 1];
        for (int i = 0; i < nums.length; i++) prefix[i + 1] = prefix[i] + nums[i];
        for (int i = nums.length - 1; i >= 0; i--) suffix[i] = suffix[i + 1] + nums[i];
        long best = Long.MAX_VALUE;
        for (int cut = 1; cut < nums.length; cut++) best = Math.min(best, Math.abs(prefix[cut] - suffix[cut]));
        return best;
    }
}
