import java.util.*;

class Solution {
    public int longestUnique(String s) {
        int best = 0;
        for (int i = 0; i < s.length(); i++)
            for (int j = i; j < s.length(); j++) {
                boolean[] seen = new boolean[26];       // check this stretch from scratch
                boolean unique = true;
                for (int t = i; t <= j; t++) {
                    int c = s.charAt(t) - 'a';
                    if (seen[c]) { unique = false; break; }
                    seen[c] = true;
                }
                if (unique) best = Math.max(best, j - i + 1);
            }
        return best;
    }
}
