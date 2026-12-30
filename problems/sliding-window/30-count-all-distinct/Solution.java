import java.util.*;

class Solution {
    public long countAllDistinct(int[] nums) {
        Map<Integer, Integer> lastAt = new HashMap<>();
        long total = 0;
        int left = 0;
        for (int r = 0; r < nums.length; r++) {
            Integer seen = lastAt.get(nums[r]);
            if (seen != null && seen >= left) left = seen + 1;   // step past the earlier copy
            lastAt.put(nums[r], r);
            total += r - left + 1;
        }
        return total;
    }
}
