import java.util.*;

class Solution {
    public String cancelCasePairs(String s) {
        StringBuilder rest = new StringBuilder(s);
        boolean changed = true;
        while (changed) {
            changed = false;
            for (int i = 0; i + 1 < rest.length(); i++) {
                char a = rest.charAt(i), b = rest.charAt(i + 1);
                if (a != b && Character.toLowerCase(a) == Character.toLowerCase(b)) {
                    rest.delete(i, i + 2);
                    changed = true;
                    break;
                }
            }
        }
        return rest.toString();
    }
}
