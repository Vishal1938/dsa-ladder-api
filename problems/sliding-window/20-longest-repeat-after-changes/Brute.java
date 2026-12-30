import java.util.*;

class Solution {
    public int longestRepeatAfterChanges(String s, int k) {
        int best = 0;
        for (int i = 0; i < s.length(); i++) {
            int[] count = new int[26];
            int mostSeen = 0;
            for (int j = i; j < s.length(); j++) {
                mostSeen = Math.max(mostSeen, ++count[s.charAt(j) - 'a']);
                if (j - i + 1 - mostSeen <= k) best = Math.max(best, j - i + 1);
            }
        }
        return best;
    }
}
