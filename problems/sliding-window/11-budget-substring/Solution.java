import java.util.*;

class Solution {
    public int longestWithinBudget(String s, String t, int budget) {
        int left = 0, best = 0;
        long cost = 0;
        for (int r = 0; r < s.length(); r++) {
            cost += Math.abs(s.charAt(r) - t.charAt(r));
            while (cost > budget) cost -= Math.abs(s.charAt(left) - t.charAt(left++));
            best = Math.max(best, r - left + 1);
        }
        return best;
    }
}
