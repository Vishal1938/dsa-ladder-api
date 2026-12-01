import java.util.*;

class Solution {
    public long maxFromEnds(int[] cards, int k) {
        int n = cards.length, middle = n - k;
        long total = 0;
        for (int x : cards) total += x;
        if (middle == 0) return total;
        long sum = 0;
        for (int i = 0; i < middle; i++) sum += cards[i];
        long leastLeftBehind = sum;
        for (int r = middle; r < n; r++) {
            sum += cards[r] - cards[r - middle];
            leastLeftBehind = Math.min(leastLeftBehind, sum);
        }
        return total - leastLeftBehind;
    }
}
