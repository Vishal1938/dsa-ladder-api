import java.util.*;

class Solution {
    public void reverseWords(char[] s) {
        reverse(s, 0, s.length - 1);                             // the whole line, so the last word leads
        int start = 0;
        for (int i = 0; i <= s.length; i++)
            if (i == s.length || s[i] == ' ') {                  // then each word back the right way round
                reverse(s, start, i - 1);
                start = i + 1;
            }
    }

    private void reverse(char[] s, int from, int to) {
        while (from < to) {
            char t = s[from];
            s[from++] = s[to];
            s[to--] = t;
        }
    }
}
