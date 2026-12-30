import java.util.*;

class Solution {
    public long countSumBetween(int[] nums, long lo, long hi) {
        return atMost(nums, hi) - atMost(nums, lo - 1);
    }

    private long atMost(int[] nums, long limit) {
        if (limit < 0) return 0;
        long sum = 0, total = 0;
        int left = 0;
        for (int r = 0; r < nums.length; r++) {
            sum += nums[r];
            while (sum > limit) sum -= nums[left++];
            total += r - left + 1;
        }
        return total;
    }
}
