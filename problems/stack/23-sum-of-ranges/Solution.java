import java.util.*;

class Solution {
    public long sumSubarrayRanges(int[] nums) {
        return total(nums, true) - total(nums, false);
    }

    /** Sum over all runs of the largest value, or of the smallest when maxima is false. */
    private long total(int[] nums, boolean maxima) {
        int n = nums.length;
        int[] stack = new int[n + 1];
        int size = 0;
        long sum = 0;
        for (int i = 0; i <= n; i++) {
            while (size > 0 && (i == n
                    || (maxima ? nums[stack[size - 1]] < nums[i] : nums[stack[size - 1]] > nums[i]))) {
                int at = stack[--size];
                int left = size == 0 ? -1 : stack[size - 1];
                sum += (long) nums[at] * (at - left) * (i - at);
            }
            if (i < n) stack[size++] = i;
        }
        return sum;
    }
}
