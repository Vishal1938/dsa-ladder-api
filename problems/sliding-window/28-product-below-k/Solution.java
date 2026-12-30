import java.util.*;

class Solution {
    public long countProductBelow(int[] nums, int k) {
        long count = 0, product = 1;
        int left = 0;
        for (int r = 0; r < nums.length; r++) {
            product *= nums[r];
            while (left <= r && product >= k) product /= nums[left++];
            count += r - left + 1;                  // every stretch ending at r that starts at or after left
        }
        return count;
    }
}
