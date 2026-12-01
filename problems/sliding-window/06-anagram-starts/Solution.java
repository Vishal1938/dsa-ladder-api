import java.util.*;

class Solution {
    public List<Integer> anagramStarts(String text, String pattern) {
        List<Integer> starts = new ArrayList<>();
        int n = text.length(), m = pattern.length();
        if (m > n) return starts;
        int[] need = new int[26], have = new int[26];
        for (int i = 0; i < m; i++) need[pattern.charAt(i) - 'a']++;
        int agree = 0;                              // letters whose two counts already match
        for (int c = 0; c < 26; c++) if (need[c] == 0) agree++;
        for (int r = 0; r < n; r++) {
            int in = text.charAt(r) - 'a';
            if (have[in] == need[in]) agree--;
            have[in]++;
            if (have[in] == need[in]) agree++;
            if (r >= m) {
                int out = text.charAt(r - m) - 'a';
                if (have[out] == need[out]) agree--;
                have[out]--;
                if (have[out] == need[out]) agree++;
            }
            if (r >= m - 1 && agree == 26) starts.add(r - m + 1);
        }
        return starts;
    }
}
