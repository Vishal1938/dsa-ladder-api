import java.util.*;

class Solution {
    public int longestAtMostKDistinct(String s, int k) {
        int[] count = new int[26];
        int kinds = 0, left = 0, best = 0;
        for (int r = 0; r < s.length(); r++) {
            if (count[s.charAt(r) - 'a']++ == 0) kinds++;      // a kind that was absent is now present
            while (kinds > k)
                if (--count[s.charAt(left++) - 'a'] == 0) kinds--;
            best = Math.max(best, r - left + 1);
        }
        return best;
    }
}
