import java.util.*;

class Solution {
    public long countWithAllThree(String s) {
        long count = 0;
        for (int i = 0; i < s.length(); i++) {
            boolean[] seen = new boolean[3];
            for (int j = i; j < s.length(); j++) {
                seen[s.charAt(j) - 'a'] = true;
                if (seen[0] && seen[1] && seen[2]) count++;
            }
        }
        return count;
    }
}
