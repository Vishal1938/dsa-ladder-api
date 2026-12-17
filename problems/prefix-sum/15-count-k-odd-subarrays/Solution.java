import java.util.*;

class Solution {
    public long countWithKOdd(int[] nums, int k) {
        Map<Integer, Long> seen = new HashMap<>();
        seen.put(0, 1L);
        long count = 0;
        int odd = 0;
        for (int value : nums) {
            odd += value & 1;                                // the only thing that matters about a reading
            count += seen.getOrDefault(odd - k, 0L);
            seen.merge(odd, 1L, Long::sum);
        }
        return count;
    }
}
