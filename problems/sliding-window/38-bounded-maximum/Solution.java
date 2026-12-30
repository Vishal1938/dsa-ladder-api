import java.util.*;

class Solution {
    public long countBoundedMax(int[] nums, int lo, int hi) {
        return atMost(nums, hi) - atMost(nums, (long) lo - 1);
    }

    private long atMost(int[] nums, long limit) {
        long total = 0, run = 0;
        for (int x : nums) {
            run = x <= limit ? run + 1 : 0;                    // an unbroken stretch of allowed readings
            total += run;                                       // every run ending here sits inside it
        }
        return total;
    }
}
