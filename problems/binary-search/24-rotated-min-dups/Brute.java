import java.util.*;

class Solution {
    public int rotatedMinDups(int[] nums) {
        int best = nums[0];
        for (int x : nums) best = Math.min(best, x);            // just look at all of them
        return best;
    }
}
