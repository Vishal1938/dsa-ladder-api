import java.util.*;

class Solution {
    public long bracketScore(String s) {
        long[] level = new long[s.length() / 2 + 1];
        int depth = 0;
        level[0] = 0;
        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) == '(') level[++depth] = 0;
            else {
                long inside = level[depth--];
                level[depth] += inside == 0 ? 1 : 2 * inside;
            }
        }
        return level[0];
    }
}
