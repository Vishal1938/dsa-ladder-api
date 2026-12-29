import java.util.*;

class Solution {
    public int longestWithDiff(int[] nums, int d) {
        int n = nums.length, longest = 0;
        int[] ending = new int[n];
        for (int j = 0; j < n; j++) {
            ending[j] = 1;
            for (int i = 0; i < j; i++)                          // look back over every earlier hold
                if ((long) nums[i] + d == nums[j]) ending[j] = Math.max(ending[j], ending[i] + 1);
            longest = Math.max(longest, ending[j]);
        }
        return longest;
    }
}
