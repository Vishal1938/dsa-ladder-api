import java.util.*;

class Solution {
    public int minMerges(int[] nums) {
        int left = 0, right = nums.length - 1, merges = 0;
        long low = nums[left], high = nums[right];
        while (left < right) {
            if (low == high) {
                left++;
                right--;
                if (left < right) {
                    low = nums[left];
                    high = nums[right];
                }
            } else if (low < high) {
                low += nums[++left];                             // the lighter side swallows its neighbour
                merges++;
            } else {
                high += nums[--right];
                merges++;
            }
        }
        return merges;
    }
}
