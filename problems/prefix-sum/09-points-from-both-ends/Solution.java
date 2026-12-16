import java.util.*;

class Solution {
    public long maxEndsScore(int[] cards, int k) {
        long fromLeft = 0;
        for (int i = 0; i < k; i++) fromLeft += cards[i];    // start with every card off the left
        long best = fromLeft, taken = fromLeft;
        for (int i = 1; i <= k; i++) {                       // then swap them for cards off the right, one by one
            taken -= cards[k - i];
            taken += cards[cards.length - i];
            best = Math.max(best, taken);
        }
        return best;
    }
}
