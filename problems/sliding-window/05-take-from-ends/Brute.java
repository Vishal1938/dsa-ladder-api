import java.util.*;

class Solution {
    public long maxFromEnds(int[] cards, int k) {
        long best = Long.MIN_VALUE;
        for (int front = 0; front <= k; front++) {   // try every split between the two ends
            long sum = 0;
            for (int i = 0; i < front; i++) sum += cards[i];
            for (int i = 0; i < k - front; i++) sum += cards[cards.length - 1 - i];
            best = Math.max(best, sum);
        }
        return best;
    }
}
