import java.util.*;

class Solution {
    public long countBalancedAB(String s) {
        long count = 0;
        for (int i = 0; i < s.length(); i++) {               // count both players' points in every stretch again
            int a = 0, b = 0;
            for (int j = i; j < s.length(); j++) {
                if (s.charAt(j) == 'a') a++;
                else if (s.charAt(j) == 'b') b++;
                if (a == b) count++;
            }
        }
        return count;
    }
}
