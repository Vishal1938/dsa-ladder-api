import java.util.*;

class Solution {
    public int longestOnes(int[] bits, int k) {
        int left = 0, zeros = 0, best = 0;
        for (int r = 0; r < bits.length; r++) {
            if (bits[r] == 0) zeros++;
            while (zeros > k) if (bits[left++] == 0) zeros--;
            best = Math.max(best, r - left + 1);
        }
        return best;
    }
}
