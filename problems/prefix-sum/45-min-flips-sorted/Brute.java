import java.util.*;

class Solution {
    public int minFlipsToSorted(String bits) {
        int n = bits.length();
        int[] onesBefore = new int[n + 1], zerosFrom = new int[n + 1];   // both sides read off full arrays
        for (int i = 0; i < n; i++) onesBefore[i + 1] = onesBefore[i] + (bits.charAt(i) == '1' ? 1 : 0);
        for (int i = n - 1; i >= 0; i--) zerosFrom[i] = zerosFrom[i + 1] + (bits.charAt(i) == '0' ? 1 : 0);
        int best = Integer.MAX_VALUE;
        for (int cut = 0; cut <= n; cut++) best = Math.min(best, onesBefore[cut] + zerosFrom[cut]);
        return best;
    }
}
