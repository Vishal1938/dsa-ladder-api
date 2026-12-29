import java.util.*;

class Solution {
    public int countHiddenWords(String s, String[] words) {
        int hidden = 0;
        for (String w : words) {                                 // one full walk of the line per word
            int at = 0;
            for (int i = 0; i < s.length() && at < w.length(); i++)
                if (s.charAt(i) == w.charAt(at)) at++;
            if (at == w.length()) hidden++;
        }
        return hidden;
    }
}
