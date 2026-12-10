import java.util.*;

class Solution {
    public String minRemovals(String s) {
        boolean[] drop = new boolean[s.length()];
        int[] openAt = new int[s.length()];
        int depth = 0;
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (c == '(') openAt[depth++] = i;
            else if (c == ')') {
                if (depth > 0) depth--;
                else drop[i] = true;                // no opener is waiting, so this one can never match
            }
        }
        while (depth > 0) drop[openAt[--depth]] = true;
        StringBuilder out = new StringBuilder(s.length());
        for (int i = 0; i < s.length(); i++) if (!drop[i]) out.append(s.charAt(i));
        return out.toString();
    }
}
