import java.util.*;

class Solution {
    public long countExactlyKDistinct(int[] nums, int k) {
        return atMost(nums, k) - atMost(nums, k - 1);
    }

    private long atMost(int[] nums, int k) {
        if (k <= 0) return 0;
        Map<Integer, Integer> inside = new HashMap<>();
        long count = 0;
        int left = 0;
        for (int r = 0; r < nums.length; r++) {
            inside.merge(nums[r], 1, Integer::sum);
            while (inside.size() > k) {
                int out = nums[left++];
                if (inside.merge(out, -1, Integer::sum) == 0) inside.remove(out);
            }
            count += r - left + 1;
        }
        return count;
    }
}
