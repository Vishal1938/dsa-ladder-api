import java.util.*;

class Solution {
    public int[] firstNegative(int[] nums, int k) {
        int[] out = new int[nums.length - k + 1];
        for (int start = 0; start + k <= nums.length; start++)  // search each window from the beginning again
            for (int t = 0; t < k; t++)
                if (nums[start + t] < 0) {
                    out[start] = nums[start + t];
                    break;
                }
        return out;
    }
}
