import java.util.*;

class Solution {
    public long countExactlyKDistinct(int[] nums, int k) {
        long count = 0;
        for (int i = 0; i < nums.length; i++) {
            Set<Integer> kinds = new HashSet<>();
            for (int j = i; j < nums.length; j++) {
                kinds.add(nums[j]);
                if (kinds.size() == k) count++;
                else if (kinds.size() > k) break;
            }
        }
        return count;
    }
}
