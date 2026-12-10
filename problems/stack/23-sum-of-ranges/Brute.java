import java.util.*;

class Solution {
    public long sumSubarrayRanges(int[] nums) {
        long total = 0;
        for (int i = 0; i < nums.length; i++) {
            int smallest = nums[i], largest = nums[i];
            for (int j = i; j < nums.length; j++) {
                smallest = Math.min(smallest, nums[j]);
                largest = Math.max(largest, nums[j]);
                total += largest - smallest;
            }
        }
        return total;
    }
}
