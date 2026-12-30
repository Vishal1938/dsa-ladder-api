import java.util.*;

class Solution {
    public long countExactlyKLetters(String s, int k) {
        long total = 0;
        for (int start = 0; start < s.length(); start++) {
            Set<Character> kinds = new HashSet<>();
            for (int end = start; end < s.length(); end++) {
                kinds.add(s.charAt(end));
                if (kinds.size() == k) total++;
            }
        }
        return total;
    }
}
