import java.util.*;

class Solution {
    public long countDigitAnagramPairs(int[] nums) {
        Map<Long, Integer> count = new HashMap<>();
        long pairs = 0;
        for (int x : nums) {
            long key = 0;
            int t = x;
            do {
                // four bits per digit: a ten-digit number can hold a digit at most ten times, and ten fits
                key += 1L << (4 * (t % 10));
                t /= 10;
            } while (t > 0);
            int seen = count.getOrDefault(key, 0);
            pairs += seen;
            count.put(key, seen + 1);
        }
        return pairs;
    }
}
