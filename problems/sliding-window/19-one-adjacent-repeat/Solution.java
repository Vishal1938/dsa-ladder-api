import java.util.*;

class Solution {
    public int longestOneRepeat(String s) {
        int left = 0, stutters = 0, best = 0;
        for (int r = 0; r < s.length(); r++) {
            if (r > left && s.charAt(r) == s.charAt(r - 1)) stutters++;   // the pair (r-1, r) is inside now
            while (stutters > 1) {
                if (left + 1 <= r && s.charAt(left) == s.charAt(left + 1)) stutters--;
                left++;
            }
            best = Math.max(best, r - left + 1);
        }
        return best;
    }
}
