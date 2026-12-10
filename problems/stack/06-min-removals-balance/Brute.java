import java.util.*;

class Solution {
    public String minRemovals(String s) {
        StringBuilder rest = new StringBuilder(s);
        boolean changed = true;
        while (changed) {                           // delete the first stray closer, then start again
            changed = false;
            int depth = 0;
            for (int i = 0; i < rest.length(); i++) {
                char c = rest.charAt(i);
                if (c == '(') depth++;
                else if (c == ')') {
                    if (depth > 0) depth--;
                    else { rest.delete(i, i + 1); changed = true; break; }
                }
            }
        }
        changed = true;
        while (changed) {                           // then the last stray opener, scanning from the right
            changed = false;
            int depth = 0;
            for (int i = rest.length() - 1; i >= 0; i--) {
                char c = rest.charAt(i);
                if (c == ')') depth++;
                else if (c == '(') {
                    if (depth > 0) depth--;
                    else { rest.delete(i, i + 1); changed = true; break; }
                }
            }
        }
        return rest.toString();
    }
}
