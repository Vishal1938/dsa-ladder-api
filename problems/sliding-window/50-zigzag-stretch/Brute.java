import java.util.*;

class Solution {
    public int longestZigzag(int[] nums) {
        int best = 1;
        for (int start = 0; start < nums.length; start++)            // test every run for the zigzag shape
            for (int end = start; end < nums.length; end++)
                if (zigzags(nums, start, end)) best = Math.max(best, end - start + 1);
        return best;
    }

    private boolean zigzags(int[] nums, int start, int end) {
        for (int i = start + 1; i <= end; i++) {
            if (nums[i] == nums[i - 1]) return false;
            if (i >= start + 2 && Integer.compare(nums[i], nums[i - 1])
                    == Integer.compare(nums[i - 1], nums[i - 2])) return false;
        }
        return true;
    }
}
