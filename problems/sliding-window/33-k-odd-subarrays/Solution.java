import java.util.*;

class Solution {
    public long countWithKOdd(int[] nums, int k) {
        return atMost(nums, k) - atMost(nums, k - 1);
    }

    private long atMost(int[] nums, int k) {
        if (k < 0) return 0;
        long count = 0;
        int left = 0, odd = 0;
        for (int r = 0; r < nums.length; r++) {
            odd += nums[r] & 1;
            while (odd > k) odd -= nums[left++] & 1;
            count += r - left + 1;
        }
        return count;
    }
}
