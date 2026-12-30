import java.util.*;

class Solution {
    public long countMaxAtLeastK(int[] nums, int k) {
        int biggest = nums[0];
        for (int x : nums) biggest = Math.max(biggest, x);
        long count = 0;
        int left = 0, copies = 0;
        for (int r = 0; r < nums.length; r++) {
            if (nums[r] == biggest) copies++;
            while (copies >= k) {                   // push left as far as it will go
                if (nums[left] == biggest) copies--;
                left++;
            }
            count += left;                          // every start before left still has enough copies
        }
        return count;
    }
}
