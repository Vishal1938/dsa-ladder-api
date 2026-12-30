import java.util.*;

class Solution {
    public int minRebalance(String s) {
        int n = s.length(), quota = n / 4;
        if (outsideFits(s, quota, 0, -1)) return 0;           // nothing reprinted at all
        int best = n;
        for (int start = 0; start < n; start++)
            for (int end = start; end < n; end++)             // re-tally the outside for every cut
                if (outsideFits(s, quota, start, end)) {
                    best = Math.min(best, end - start + 1);
                    break;
                }
        return best;
    }

    private boolean outsideFits(String s, int quota, int start, int end) {
        int[] outside = new int[4];
        for (int i = 0; i < s.length(); i++)
            if (i < start || i > end) outside[s.charAt(i) - 'A']++;
        for (int c : outside) if (c > quota) return false;
        return true;
    }
}
