import java.util.*;

class Solution {
    public int longestUnique(String s) {
        int[] lastAt = new int[26];
        Arrays.fill(lastAt, -1);
        int left = 0, best = 0;
        for (int r = 0; r < s.length(); r++) {
            int c = s.charAt(r) - 'a';
            if (lastAt[c] >= left) left = lastAt[c] + 1;   // jump past the earlier copy
            lastAt[c] = r;
            best = Math.max(best, r - left + 1);
        }
        return best;
    }
}
