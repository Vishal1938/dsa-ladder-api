import java.util.*;

class Solution {
    public String removeKDuplicates(String s, int k) {
        StringBuilder rest = new StringBuilder(s);
        boolean changed = true;
        while (changed) {                           // clear the leftmost run of k, then start again
            changed = false;
            for (int i = 0; i + k <= rest.length(); i++) {
                boolean same = true;
                for (int j = 1; j < k && same; j++) same = rest.charAt(i + j) == rest.charAt(i);
                if (same) {
                    rest.delete(i, i + k);
                    changed = true;
                    break;
                }
            }
        }
        return rest.toString();
    }
}
