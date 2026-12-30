import java.util.*;

class Solution {
    public long countSumWithin(int[] nums, long k) {
        long sum = 0, total = 0;
        int left = 0;
        for (int r = 0; r < nums.length; r++) {
            sum += nums[r];
            while (sum > k) sum -= nums[left++];
            total += r - left + 1;                             // every start inside the window works
        }
        return total;
    }
}
