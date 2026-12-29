import java.util.*;

class Solution {
    public long countPairsWithDiff(int[] nums, int d) {
        long pairs = 0;
        for (int i = 0; i < nums.length; i++)
            for (int j = i + 1; j < nums.length; j++)
                if (Math.abs((long) nums[i] - nums[j]) == d) pairs++;
        return pairs;
    }
}
