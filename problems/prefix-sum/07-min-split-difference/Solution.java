import java.util.*;

class Solution {
    public long minSplitDiff(int[] nums) {
        long total = 0;
        for (int value : nums) total += value;
        long left = 0, best = Long.MAX_VALUE;
        for (int i = 0; i + 1 < nums.length; i++) {          // the cut after i, so both sides stay non-empty
            left += nums[i];
            best = Math.min(best, Math.abs(2 * left - total));
        }
        return best;
    }
}
