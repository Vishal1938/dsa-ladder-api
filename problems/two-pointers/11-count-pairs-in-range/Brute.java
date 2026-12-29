import java.util.*;

class Solution {
    public long countPairsInRange(int[] nums, long lo, long hi) {
        long pairs = 0;
        for (int i = 0; i < nums.length; i++)
            for (int j = i + 1; j < nums.length; j++) {
                long sum = (long) nums[i] + nums[j];
                if (sum >= lo && sum <= hi) pairs++;
            }
        return pairs;
    }
}
