import java.util.*;

class Solution {
    public int[] missingAndRepeated(int[] nums) {
        int repeated = -1;
        for (int x : nums) {
            int slot = Math.abs(x) - 1;
            if (nums[slot] < 0) repeated = Math.abs(x);          // this slot was marked already
            else nums[slot] = -nums[slot];
        }
        int missing = -1;
        for (int i = 0; i < nums.length; i++) if (nums[i] > 0) missing = i + 1;
        return new int[]{repeated, missing};
    }
}
