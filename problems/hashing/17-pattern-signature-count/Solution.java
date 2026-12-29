import java.util.*;

class Solution {
    public int countMatching(String[] words, String pattern) {
        String wanted = signature(pattern);
        int matching = 0;
        for (String w : words) if (signature(w).equals(wanted)) matching++;
        return matching;
    }

    private String signature(String s) {
        Map<Character, Integer> firstAt = new HashMap<>();
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            firstAt.putIfAbsent(c, firstAt.size());              // the 0th new letter, the 1st new letter, ...
            sb.append(firstAt.get(c)).append(',');
        }
        return sb.toString();
    }
}
