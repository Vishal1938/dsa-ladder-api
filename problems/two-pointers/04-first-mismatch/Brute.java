import java.util.*;

class Solution {
    public int firstMismatch(String s) {
        String backwards = new StringBuilder(s).reverse().toString();   // build the mirror, then compare
        for (int i = 0; i < s.length(); i++)
            if (s.charAt(i) != backwards.charAt(i)) return Math.min(i, s.length() - 1 - i);
        return -1;
    }
}
