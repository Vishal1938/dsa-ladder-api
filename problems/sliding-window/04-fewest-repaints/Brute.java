import java.util.*;

class Solution {
    public int minRepaints(String blocks, int k) {
        int best = Integer.MAX_VALUE;
        for (int i = 0; i + k <= blocks.length(); i++) {
            int white = 0;
            for (int j = i; j < i + k; j++) if (blocks.charAt(j) == 'W') white++;
            best = Math.min(best, white);
        }
        return best;
    }
}
