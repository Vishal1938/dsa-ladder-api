import java.util.*;

class Solution {
    public int longestBalanced(String s) {
        int best = 0;
        for (int i = 0; i < s.length(); i++) {               // count both kinds in every stretch again
            int vowels = 0, consonants = 0;
            for (int j = i; j < s.length(); j++) {
                if ("aeiou".indexOf(s.charAt(j)) >= 0) vowels++;
                else consonants++;
                if (vowels == consonants) best = Math.max(best, j - i + 1);
            }
        }
        return best;
    }
}
