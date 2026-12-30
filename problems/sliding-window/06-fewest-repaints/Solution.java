import java.util.*;

class Solution {
    public int minRepaints(String blocks, int k) {
        int white = 0;
        for (int i = 0; i < k; i++) if (blocks.charAt(i) == 'W') white++;
        int best = white;
        for (int r = k; r < blocks.length(); r++) {
            if (blocks.charAt(r) == 'W') white++;
            if (blocks.charAt(r - k) == 'W') white--;
            best = Math.min(best, white);
        }
        return best;
    }
}
