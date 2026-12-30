import java.util.*;

class Solution {
    public int longestAtMostKDistinct(String s, int k) {
        int best = 0;
        for (int start = 0; start < s.length(); start++) {     // count the kinds of every run again
            Set<Character> kinds = new HashSet<>();
            for (int end = start; end < s.length(); end++) {
                kinds.add(s.charAt(end));
                if (kinds.size() <= k) best = Math.max(best, end - start + 1);
            }
        }
        return best;
    }
}
