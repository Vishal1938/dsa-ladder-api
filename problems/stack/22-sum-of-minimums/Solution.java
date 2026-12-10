import java.util.*;

class Solution {
    public long sumSubarrayMins(int[] nums) {
        int n = nums.length;
        int[] stack = new int[n + 1];
        int size = 0;
        long total = 0;
        for (int i = 0; i <= n; i++) {
            // strictly smaller on the way in, so equal values are settled by the later one only
            while (size > 0 && (i == n || nums[stack[size - 1]] > nums[i])) {
                int at = stack[--size];
                int left = size == 0 ? -1 : stack[size - 1];
                total += (long) nums[at] * (at - left) * (i - at);
            }
            if (i < n) stack[size++] = i;
        }
        return total;
    }
}
