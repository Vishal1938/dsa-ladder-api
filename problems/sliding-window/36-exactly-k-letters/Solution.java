import java.util.*;

class Solution {
    public long countExactlyKLetters(String s, int k) {
        return atMost(s, k) - atMost(s, k - 1);
    }

    private long atMost(String s, int k) {
        if (k <= 0) return 0;
        int[] count = new int[26];
        int kinds = 0, left = 0;
        long total = 0;
        for (int r = 0; r < s.length(); r++) {
            if (count[s.charAt(r) - 'a']++ == 0) kinds++;
            while (kinds > k)
                if (--count[s.charAt(left++) - 'a'] == 0) kinds--;
            total += r - left + 1;
        }
        return total;
    }
}
