import java.util.*;

class Solution {
    public long countScoreBelow(int[] nums, long k) {
        long count = 0;
        for (int i = 0; i < nums.length; i++) {
            long sum = 0;
            for (int j = i; j < nums.length; j++) {
                sum += nums[j];
                if (sum * (j - i + 1) >= k) break;
                count++;
            }
        }
        return count;
    }
}
