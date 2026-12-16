import java.util.*;

class Solution {
    public int longestBalanced(String s) {
        Map<Integer, Integer> firstAt = new HashMap<>();
        firstAt.put(0, -1);
        int balance = 0, best = 0;
        for (int i = 0; i < s.length(); i++) {
            balance += "aeiou".indexOf(s.charAt(i)) >= 0 ? 1 : -1;
            Integer seen = firstAt.get(balance);
            if (seen == null) firstAt.put(balance, i);
            else best = Math.max(best, i - seen);
        }
        return best;
    }
}
