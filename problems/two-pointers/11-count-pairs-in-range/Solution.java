import java.util.*;

class Solution {
    public long countPairsInRange(int[] nums, long lo, long hi) {
        Arrays.sort(nums);
        return atMost(nums, hi) - atMost(nums, lo - 1);
    }

    private long atMost(int[] sorted, long limit) {
        long pairs = 0;
        int left = 0, right = sorted.length - 1;
        while (left < right) {
            if ((long) sorted[left] + sorted[right] <= limit) {
                pairs += right - left;                       // left fits with everything up to right
                left++;
            } else right--;
        }
        return pairs;
    }
}
