import java.util.*;

class Solution {
    public String minCoverWindow(String s, String t) {
        int[] need = new int[26];
        for (int i = 0; i < t.length(); i++) need[t.charAt(i) - 'a']++;
        int bestLeft = -1, bestLen = Integer.MAX_VALUE;
        for (int i = 0; i < s.length(); i++) {
            int[] have = new int[26];
            for (int j = i; j < s.length(); j++) {
                have[s.charAt(j) - 'a']++;
                boolean covers = true;
                for (int c = 0; c < 26; c++) if (have[c] < need[c]) { covers = false; break; }
                if (covers) {
                    if (j - i + 1 < bestLen) { bestLen = j - i + 1; bestLeft = i; }
                    break;                          // shortest stretch starting at i
                }
            }
        }
        return bestLeft < 0 ? "" : s.substring(bestLeft, bestLeft + bestLen);
    }
}
