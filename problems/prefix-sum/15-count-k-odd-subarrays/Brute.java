import java.util.*;

class Solution {
    public long countWithKOdd(int[] nums, int k) {
        long count = 0;
        for (int i = 0; i < nums.length; i++) {              // count the odd readings of every run again
            int odd = 0;
            for (int j = i; j < nums.length; j++) {
                if (nums[j] % 2 != 0) odd++;
                if (odd == k) count++;
            }
        }
        return count;
    }
}
