import java.util.*;

class Solution {
    public long countOddSums(int[] nums) {
        long count = 0;
        for (int i = 0; i < nums.length; i++) {              // add up every run again and look at its total
            long sum = 0;
            for (int j = i; j < nums.length; j++) {
                sum += nums[j];
                if (Math.abs(sum % 2) == 1) count++;
            }
        }
        return count;
    }
}
