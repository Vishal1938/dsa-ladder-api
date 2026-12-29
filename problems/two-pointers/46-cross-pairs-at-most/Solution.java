import java.util.*;

class Solution {
    public long countCrossAtMost(int[] a, int[] b, long t) {
        long pairs = 0;
        int j = b.length - 1;
        for (int i = 0; i < a.length; i++) {
            // a only grows, so the last pudding that fits can only move left
            while (j >= 0 && (long) a[i] + b[j] > t) j--;
            if (j < 0) break;
            pairs += j + 1;                                       // everything up to j fits with this starter
        }
        return pairs;
    }
}
