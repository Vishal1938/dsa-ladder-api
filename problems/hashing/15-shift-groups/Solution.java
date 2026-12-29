import java.util.*;

class Solution {
    public List<List<String>> groupShifted(String[] words) {
        // a LinkedHashMap keeps the groups in the order their first word turned up
        Map<String, List<String>> groups = new LinkedHashMap<>();
        for (String w : words) groups.computeIfAbsent(key(w), g -> new ArrayList<>()).add(w);
        return new ArrayList<>(groups.values());
    }

    private String key(String w) {
        StringBuilder sb = new StringBuilder();
        sb.append(w.length()).append(':');
        for (int i = 1; i < w.length(); i++)                     // shifting moves both letters equally,
            sb.append((w.charAt(i) - w.charAt(i - 1) + 26) % 26).append(',');   // so the gap never moves
        return sb.toString();
    }
}
