import java.util.*;

class Solution {
    public int shortestAllValues(int[] nums) {
        Set<Integer> designs = new HashSet<>();
        for (int x : nums) designs.add(x);
        int need = designs.size(), best = Integer.MAX_VALUE;
        for (int start = 0; start < nums.length; start++) {
            Set<Integer> seen = new HashSet<>();                  // rebuilt for every run
            for (int end = start; end < nums.length; end++) {
                seen.add(nums[end]);
                if (seen.size() == need) {
                    best = Math.min(best, end - start + 1);
                    break;
                }
            }
        }
        return best;
    }
}
