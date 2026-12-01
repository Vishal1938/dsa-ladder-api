import java.util.*;

class Solution {
    public int longestWithinBudget(String s, String t, int budget) {
        int best = 0;
        for (int i = 0; i < s.length(); i++) {
            long cost = 0;
            for (int j = i; j < s.length(); j++) {
                cost += Math.abs(s.charAt(j) - t.charAt(j));
                if (cost > budget) break;
                best = Math.max(best, j - i + 1);
            }
        }
        return best;
    }
}
