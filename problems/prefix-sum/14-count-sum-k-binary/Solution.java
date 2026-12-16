import java.util.*;

class Solution {
    public long countBinarySum(int[] bits, int goal) {
        Map<Integer, Long> seen = new HashMap<>();
        seen.put(0, 1L);                                     // the empty prefix has no switches on
        long count = 0;
        int sum = 0;
        for (int value : bits) {
            sum += value;
            count += seen.getOrDefault(sum - goal, 0L);
            seen.merge(sum, 1L, Long::sum);
        }
        return count;
    }
}
