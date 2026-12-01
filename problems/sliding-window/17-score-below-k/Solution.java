import java.util.*;

class Solution {
    public long countScoreBelow(int[] nums, long k) {
        long count = 0, sum = 0;
        int left = 0;
        for (int r = 0; r < nums.length; r++) {
            sum += nums[r];
            while (left <= r && sum * (r - left + 1) >= k) sum -= nums[left++];
            count += r - left + 1;
        }
        return count;
    }
}
