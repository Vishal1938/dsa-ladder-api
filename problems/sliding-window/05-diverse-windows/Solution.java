import java.util.*;

class Solution {
    public int countDiverseWindows(int[] nums, int k, int m) {
        Map<Integer, Integer> inWindow = new HashMap<>();
        int varied = 0;
        for (int r = 0; r < nums.length; r++) {
            inWindow.merge(nums[r], 1, Integer::sum);
            if (r >= k) {
                int gone = nums[r - k];
                if (inWindow.merge(gone, -1, Integer::sum) == 0) inWindow.remove(gone);   // or size() lies
            }
            if (r >= k - 1 && inWindow.size() >= m) varied++;
        }
        return varied;
    }
}
