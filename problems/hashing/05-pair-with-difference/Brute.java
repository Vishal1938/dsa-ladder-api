import java.util.*;

class Solution {
    public int[] pairWithDiff(int[] nums, int d) {
        for (int j = 0; j < nums.length; j++)
            for (int i = 0; i < j; i++)
                if (Math.abs((long) nums[i] - nums[j]) == d) return new int[]{i, j};
        return new int[]{-1, -1};
    }
}
