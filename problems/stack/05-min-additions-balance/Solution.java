import java.util.*;

class Solution {
    public int minAdditions(String s) {
        int waiting = 0, needOpeners = 0;           // openers still unclosed, and closers that came too early
        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) == '(') waiting++;
            else if (waiting > 0) waiting--;
            else needOpeners++;
        }
        return waiting + needOpeners;
    }
}
