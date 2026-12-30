import java.util.*;

class Solution {
    public int longestOnes(int[] bits, int k) {
        int best = 0;
        for (int i = 0; i < bits.length; i++) {
            int zeros = 0;
            for (int j = i; j < bits.length; j++) {
                if (bits[j] == 0) zeros++;
                if (zeros > k) break;
                best = Math.max(best, j - i + 1);
            }
        }
        return best;
    }
}
