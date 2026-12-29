import java.util.*;

class Solution {
    public int firstMissing1toN(int[] nums) {
        for (int x : nums) {
            int slot = Math.abs(x) - 1;                          // every value is in range, so this is safe
            if (nums[slot] > 0) nums[slot] = -nums[slot];
        }
        for (int i = 0; i < nums.length; i++) if (nums[i] > 0) return i + 1;
        return nums.length + 1;
    }
}
