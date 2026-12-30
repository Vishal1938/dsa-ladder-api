import java.util.*;

class Solution {
    public long bestDistinctWindow(int[] nums, int k) {
        Map<Integer, Integer> inWindow = new HashMap<>();
        long sum = 0, best = 0;
        int doubled = 0;                                       // how many values sit inside more than once
        for (int r = 0; r < nums.length; r++) {
            sum += nums[r];
            if (inWindow.merge(nums[r], 1, Integer::sum) == 2) doubled++;
            if (r >= k) {
                int gone = nums[r - k];
                sum -= gone;
                if (inWindow.merge(gone, -1, Integer::sum) == 1) doubled--;
                if (inWindow.get(gone) == 0) inWindow.remove(gone);
            }
            if (r >= k - 1 && doubled == 0) best = Math.max(best, sum);
        }
        return best;
    }
}
