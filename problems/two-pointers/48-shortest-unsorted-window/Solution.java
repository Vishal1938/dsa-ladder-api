import java.util.*;

class Solution {
    public int shortestUnsorted(int[] nums) {
        int n = nums.length, end = -1, start = 0;
        int highest = nums[0];
        for (int i = 1; i < n; i++) {                             // anything under the running max is misplaced
            highest = Math.max(highest, nums[i]);
            if (nums[i] < highest) end = i;
        }
        if (end < 0) return 0;
        int lowest = nums[n - 1];
        for (int i = n - 2; i >= 0; i--) {                         // and anything over the running min is too
            lowest = Math.min(lowest, nums[i]);
            if (nums[i] > lowest) start = i;
        }
        return end - start + 1;
    }
}
