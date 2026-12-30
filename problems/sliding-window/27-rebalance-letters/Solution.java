import java.util.*;

class Solution {
    public int minRebalance(String s) {
        int n = s.length(), quota = n / 4;
        int[] outside = new int[4];
        for (int i = 0; i < n; i++) outside[s.charAt(i) - 'A']++;
        if (fits(outside, quota)) return 0;
        int left = 0, best = n;
        for (int r = 0; r < n; r++) {
            outside[s.charAt(r) - 'A']--;                     // r joins the part being reprinted
            while (left <= r && fits(outside, quota)) {
                best = Math.min(best, r - left + 1);
                outside[s.charAt(left++) - 'A']++;            // and left goes back outside
            }
        }
        return best;
    }

    private boolean fits(int[] outside, int quota) {
        for (int c : outside) if (c > quota) return false;
        return true;
    }
}
