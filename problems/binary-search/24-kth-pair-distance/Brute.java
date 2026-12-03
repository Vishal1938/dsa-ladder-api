import java.util.*;

class Solution {
    public int kthPairDistance(int[] nums, int k) {
        for (int distance = 0; ; distance++) {      // smallest distance with at least k pairs inside it
            long pairs = 0;
            for (int i = 0; i < nums.length; i++)
                for (int j = i + 1; j < nums.length; j++)
                    if (Math.abs(nums[i] - nums[j]) <= distance) pairs++;
            if (pairs >= k) return distance;
        }
    }
}
