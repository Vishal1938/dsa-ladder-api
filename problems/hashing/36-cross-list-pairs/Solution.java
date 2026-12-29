import java.util.*;

class Solution {
    public long countCrossPairs(int[] a, int[] b, int target) {
        Map<Integer, Integer> count = new HashMap<>();
        for (int x : a) count.merge(x, 1, Integer::sum);
        long pairs = 0;
        for (int y : b) {
            long wanted = (long) target - y;                     // may fall outside int, and then nothing matches
            if (wanted >= Integer.MIN_VALUE && wanted <= Integer.MAX_VALUE)
                pairs += count.getOrDefault((int) wanted, 0);
        }
        return pairs;
    }
}
