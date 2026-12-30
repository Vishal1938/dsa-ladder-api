import java.util.*;

class Solution {
    public int longestOneRepeat(String s) {
        int best = 0;
        for (int start = 0; start < s.length(); start++) {     // count the stutters of every run again
            int stutters = 0;
            for (int end = start; end < s.length(); end++) {
                if (end > start && s.charAt(end) == s.charAt(end - 1)) stutters++;
                if (stutters > 1) break;
                best = Math.max(best, end - start + 1);
            }
        }
        return best;
    }
}
