import java.util.*;

class Solution {
    public int shortestKCopies(int[] nums, int x, int k) {
        int best = Integer.MAX_VALUE;
        for (int start = 0; start < nums.length; start++) {
            int copies = 0;
            for (int end = start; end < nums.length; end++) {   // count the copies of every run again
                if (nums[end] == x) copies++;
                if (copies >= k) {
                    best = Math.min(best, end - start + 1);
                    break;
                }
            }
        }
        return best == Integer.MAX_VALUE ? -1 : best;
    }
}
