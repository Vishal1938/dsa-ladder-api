import java.util.*;

class Solution {
    public String reorganize(String s) {
        int[] count = new int[26];
        for (int i = 0; i < s.length(); i++) count[s.charAt(i) - 'a']++;
        StringBuilder out = new StringBuilder(s.length());
        int previous = -1;
        for (int placed = 0; placed < s.length(); placed++) {
            int pick = -1;                                       // look through all 26 letters at every position
            for (int letter = 0; letter < 26; letter++) {
                if (letter == previous || count[letter] == 0) continue;
                if (pick < 0 || count[letter] > count[pick]) pick = letter;
            }
            if (pick < 0) return "";
            out.append((char) ('a' + pick));
            count[pick]--;
            previous = pick;
        }
        return out.toString();
    }
}
