import java.util.*;

class Solution {
    public String cancelPairs(String s) {
        StringBuilder rest = new StringBuilder(s);
        boolean changed = true;
        while (changed) {                           // delete the first pair you can find, over and over
            changed = false;
            for (int i = 0; i + 1 < rest.length(); i++)
                if (rest.charAt(i) == rest.charAt(i + 1)) {
                    rest.delete(i, i + 2);
                    changed = true;
                    break;
                }
        }
        return rest.toString();
    }
}
