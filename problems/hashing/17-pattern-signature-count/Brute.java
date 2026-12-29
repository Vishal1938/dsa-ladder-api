import java.util.*;

class Solution {
    public int countMatching(String[] words, String pattern) {
        int matching = 0;
        for (String w : words) if (follows(w, pattern)) matching++;
        return matching;
    }

    private boolean follows(String w, String pattern) {
        if (w.length() != pattern.length()) return false;
        Map<Character, Character> forward = new HashMap<>(), backward = new HashMap<>();
        for (int i = 0; i < w.length(); i++) {                   // the pairing checked afresh, both ways
            char from = w.charAt(i), to = pattern.charAt(i);
            Character was = forward.putIfAbsent(from, to);
            if (was != null && was != to) return false;
            Character back = backward.putIfAbsent(to, from);
            if (back != null && back != from) return false;
        }
        return true;
    }
}
