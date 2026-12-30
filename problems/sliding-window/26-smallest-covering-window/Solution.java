import java.util.*;

class Solution {
    public String minCoverWindow(String s, String t) {
        int[] need = new int[26];
        int missing = t.length();
        for (int i = 0; i < t.length(); i++) need[t.charAt(i) - 'a']++;
        int bestLeft = 0, bestLen = Integer.MAX_VALUE, left = 0;
        for (int r = 0; r < s.length(); r++) {
            if (need[s.charAt(r) - 'a']-- > 0) missing--;
            while (missing == 0) {
                if (r - left + 1 < bestLen) {       // strict, so the leftmost shortest wins
                    bestLen = r - left + 1;
                    bestLeft = left;
                }
                if (need[s.charAt(left++) - 'a']++ >= 0) missing++;
            }
        }
        return bestLen == Integer.MAX_VALUE ? "" : s.substring(bestLeft, bestLeft + bestLen);
    }
}
