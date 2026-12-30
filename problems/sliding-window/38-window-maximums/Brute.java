import java.util.*;

class Solution {
    public int[] windowMax(int[] nums, int k) {
        int[] best = new int[nums.length - k + 1];
        for (int i = 0; i + k <= nums.length; i++) {
            int top = nums[i];
            for (int j = i; j < i + k; j++) top = Math.max(top, nums[j]);
            best[i] = top;
        }
        return best;
    }
}
