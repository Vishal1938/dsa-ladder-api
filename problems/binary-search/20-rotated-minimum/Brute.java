import java.util.*;

class Solution {
    public int rotatedMin(int[] nums) {
        int best = nums[0];
        for (int x : nums) best = Math.min(best, x);
        return best;
    }
}
