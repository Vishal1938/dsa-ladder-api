import java.util.*;

class Solution {
    public long countAllDistinct(int[] nums) {
        long total = 0;
        for (int start = 0; start < nums.length; start++) {
            Set<Integer> seen = new HashSet<>();
            for (int end = start; end < nums.length; end++) {
                if (!seen.add(nums[end])) break;
                total++;
            }
        }
        return total;
    }
}
