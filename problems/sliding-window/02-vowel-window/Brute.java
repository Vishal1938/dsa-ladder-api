import java.util.*;

class Solution {
    public int maxVowels(String s, int k) {
        int best = 0;
        for (int i = 0; i + k <= s.length(); i++) {
            int inside = 0;
            for (int j = i; j < i + k; j++) {
                char c = s.charAt(j);
                if (c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u') inside++;
            }
            best = Math.max(best, inside);
        }
        return best;
    }
}
