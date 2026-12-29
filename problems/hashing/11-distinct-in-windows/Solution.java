import java.util.*;

class Solution {
    public int[] distinctInWindows(int[] nums, int k) {
        Map<Integer, Integer> inWindow = new HashMap<>();
        int[] answer = new int[nums.length - k + 1];
        for (int i = 0; i < nums.length; i++) {
            inWindow.merge(nums[i], 1, Integer::sum);
            if (i >= k) {
                int leaving = nums[i - k];
                int left = inWindow.get(leaving) - 1;
                if (left == 0) inWindow.remove(leaving);     // a key left at zero would still be counted
                else inWindow.put(leaving, left);
            }
            if (i >= k - 1) answer[i - k + 1] = inWindow.size();
        }
        return answer;
    }
}
