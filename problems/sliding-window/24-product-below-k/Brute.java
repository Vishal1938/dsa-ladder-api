import java.util.*;

class Solution {
    public long countProductBelow(int[] nums, int k) {
        long count = 0;
        for (int i = 0; i < nums.length; i++) {
            long product = 1;
            for (int j = i; j < nums.length; j++) {
                product *= nums[j];
                if (product >= k) break;
                count++;
            }
        }
        return count;
    }
}
