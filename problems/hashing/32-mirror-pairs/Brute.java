import java.util.*;

class Solution {
    public long countMirrorPairs(int[] nums) {
        long pairs = 0;
        for (int i = 0; i < nums.length; i++)
            for (int j = i + 1; j < nums.length; j++)
                if ((long) nums[i] - nums[j] == j - i) pairs++;
        return pairs;
    }
}
