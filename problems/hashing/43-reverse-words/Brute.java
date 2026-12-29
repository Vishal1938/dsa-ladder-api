import java.util.*;

class Solution {
    public void reverseWords(char[] s) {
        String[] words = new String(s).split(" ");               // a whole second copy of the line
        StringBuilder sb = new StringBuilder(s.length);
        for (int i = words.length - 1; i >= 0; i--) {
            sb.append(words[i]);
            if (i > 0) sb.append(' ');
        }
        for (int i = 0; i < s.length; i++) s[i] = sb.charAt(i);
    }
}
