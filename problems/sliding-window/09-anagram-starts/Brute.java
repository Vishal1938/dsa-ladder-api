import java.util.*;

class Solution {
    public List<Integer> anagramStarts(String text, String pattern) {
        List<Integer> starts = new ArrayList<>();
        int n = text.length(), m = pattern.length();
        int[] need = new int[26];
        for (int i = 0; i < m; i++) need[pattern.charAt(i) - 'a']++;
        for (int i = 0; i + m <= n; i++) {
            int[] have = new int[26];
            for (int j = i; j < i + m; j++) have[text.charAt(j) - 'a']++;
            boolean same = true;
            for (int c = 0; c < 26; c++) if (have[c] != need[c]) { same = false; break; }
            if (same) starts.add(i);
        }
        return starts;
    }
}
