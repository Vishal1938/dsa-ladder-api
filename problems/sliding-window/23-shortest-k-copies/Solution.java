import java.util.*;

class Solution {
    public int shortestKCopies(int[] nums, int x, int k) {
        int left = 0, copies = 0, best = Integer.MAX_VALUE;
        for (int r = 0; r < nums.length; r++) {
            if (nums[r] == x) copies++;
            while (copies >= k) {                            // squeeze while it is still good enough
                best = Math.min(best, r - left + 1);
                if (nums[left++] == x) copies--;
            }
        }
        return best == Integer.MAX_VALUE ? -1 : best;
    }
}
