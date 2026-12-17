import java.util.*;

class Solution {
    public long maxEndsScore(int[] cards, int k) {
        // the cards left behind are one run of length n - k, so take the total minus the worst such run
        int n = cards.length, keep = n - k;
        long total = 0;
        for (int value : cards) total += value;
        if (keep == 0) return total;
        long[] prefix = new long[n + 1];
        for (int i = 0; i < n; i++) prefix[i + 1] = prefix[i] + cards[i];
        long smallestRun = Long.MAX_VALUE;
        for (int start = 0; start + keep <= n; start++)
            smallestRun = Math.min(smallestRun, prefix[start + keep] - prefix[start]);
        return total - smallestRun;
    }
}
