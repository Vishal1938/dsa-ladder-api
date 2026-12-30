import java.util.*;

class Solution {
    public long countMaxAtLeastK(int[] nums, int k) {
        int biggest = nums[0];
        for (int x : nums) biggest = Math.max(biggest, x);
        long count = 0;
        for (int i = 0; i < nums.length; i++) {
            int copies = 0;
            for (int j = i; j < nums.length; j++) {
                if (nums[j] == biggest) copies++;
                if (copies >= k) count++;
            }
        }
        return count;
    }
}
