import java.util.*;

class Solution {
    public int longestRepeatAfterChanges(String s, int k) {
        int[] count = new int[26];
        int left = 0, mostSeen = 0, best = 0;
        for (int r = 0; r < s.length(); r++) {
            // mostSeen is never lowered: a window can only beat the record once the record itself grows
            mostSeen = Math.max(mostSeen, ++count[s.charAt(r) - 'a']);
            while (r - left + 1 - mostSeen > k) count[s.charAt(left++) - 'a']--;
            best = Math.max(best, r - left + 1);
        }
        return best;
    }
}
