import java.util.*;

class Solution {
    public int maxVowels(String s, int k) {
        int inside = 0;
        for (int i = 0; i < k; i++) if (isVowel(s.charAt(i))) inside++;
        int best = inside;
        for (int r = k; r < s.length(); r++) {
            if (isVowel(s.charAt(r))) inside++;
            if (isVowel(s.charAt(r - k))) inside--;
            best = Math.max(best, inside);
        }
        return best;
    }

    private boolean isVowel(char c) {
        return c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u';
    }
}
