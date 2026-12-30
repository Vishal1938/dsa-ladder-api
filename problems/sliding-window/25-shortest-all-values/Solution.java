import java.util.*;

class Solution {
    public int shortestAllValues(int[] nums) {
        Set<Integer> designs = new HashSet<>();
        for (int x : nums) designs.add(x);
        int need = designs.size();
        Map<Integer, Integer> inWindow = new HashMap<>();
        int left = 0, have = 0, best = Integer.MAX_VALUE;
        for (int r = 0; r < nums.length; r++) {
            if (inWindow.merge(nums[r], 1, Integer::sum) == 1) have++;     // a design new to the window
            while (have == need) {
                best = Math.min(best, r - left + 1);
                int gone = nums[left++];
                if (inWindow.merge(gone, -1, Integer::sum) == 0) have--;
            }
        }
        return best;
    }
}
