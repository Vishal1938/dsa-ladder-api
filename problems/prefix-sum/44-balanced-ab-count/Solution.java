import java.util.*;

class Solution {
    public long countBalancedAB(String s) {
        Map<Integer, Long> seen = new HashMap<>();
        seen.put(0, 1L);
        long count = 0;
        int lead = 0;
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (c == 'a') lead++;
            else if (c == 'b') lead--;                       // a let leaves the lead exactly where it was
            count += seen.getOrDefault(lead, 0L);
            seen.merge(lead, 1L, Long::sum);
        }
        return count;
    }
}
