import java.util.*;

class Solution {
    public long countMirrorPairs(int[] nums) {
        Map<Long, Integer> count = new HashMap<>();
        long pairs = 0;
        for (int i = 0; i < nums.length; i++) {
            long key = (long) nums[i] + i;                       // nums[i] + i == nums[j] + j
            int seen = count.getOrDefault(key, 0);
            pairs += seen;
            count.put(key, seen + 1);
        }
        return pairs;
    }
}
