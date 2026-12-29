import java.util.*;

class Solution {
    public int minDeletions(String s) {
        int[] count = new int[26];
        for (int i = 0; i < s.length(); i++) count[s.charAt(i) - 'a']++;
        for (int i = 0; i < 26; i++)                             // selection sort, biggest first
            for (int j = i + 1; j < 26; j++)
                if (count[j] > count[i]) {
                    int t = count[i];
                    count[i] = count[j];
                    count[j] = t;
                }
        int moves = 0, allowed = Integer.MAX_VALUE;
        for (int times : count) {                                // each kept count must come in under the last
            int keep = Math.min(times, Math.max(allowed, 0));
            moves += times - keep;
            allowed = keep - 1;
        }
        return moves;
    }
}
