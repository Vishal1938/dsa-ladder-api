import java.util.*;

class Solution {
    public long countPairsWithDiff(int[] nums, int d) {
        Map<Long, Integer> count = new HashMap<>();
        long pairs = 0;
        for (int value : nums) {
            long x = value;
            // when d is 0 both partners are x itself, and counting it twice would double every pair
            if (d == 0) pairs += count.getOrDefault(x, 0);
            else pairs += count.getOrDefault(x - d, 0) + (long) count.getOrDefault(x + d, 0);
            count.merge(x, 1, Integer::sum);
        }
        return pairs;
    }
}
