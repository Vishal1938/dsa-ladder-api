import java.util.*;

class Solution {
    public int smallestSpread(int[] scores, int k) {
        Arrays.sort(scores);
        int best = Integer.MAX_VALUE;
        for (int start = 0; start + k <= scores.length; start++)   // the two ends are the whole story
            best = Math.min(best, scores[start + k - 1] - scores[start]);
        return best;
    }
}
