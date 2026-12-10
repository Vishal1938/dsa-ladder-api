import java.util.*;

class Solution {
    public long sumSubarrayMins(int[] nums) {
        long total = 0;
        for (int i = 0; i < nums.length; i++) {
            int smallest = nums[i];
            for (int j = i; j < nums.length; j++) {
                smallest = Math.min(smallest, nums[j]);
                total += smallest;
            }
        }
        return total;
    }
}
