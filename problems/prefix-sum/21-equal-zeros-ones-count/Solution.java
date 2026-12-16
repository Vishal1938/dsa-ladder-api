import java.util.*;

class Solution {
    public long countEqual01(int[] bits) {
        Map<Integer, Long> seen = new HashMap<>();
        seen.put(0, 1L);
        long count = 0;
        int balance = 0;
        for (int value : bits) {
            balance += value == 1 ? 1 : -1;
            count += seen.getOrDefault(balance, 0L);         // every earlier equal balance closes an even run
            seen.merge(balance, 1L, Long::sum);
        }
        return count;
    }
}
