import java.util.*;

class Solution {
    public int smallestSpread(int[] scores, int k) {
        Integer[] order = new Integer[scores.length];              // a different sort, over boxed values
        for (int i = 0; i < scores.length; i++) order[i] = scores[i];
        Arrays.sort(order, Comparator.naturalOrder());
        int best = Integer.MAX_VALUE;
        for (int start = 0; start + k <= order.length; start++)
            best = Math.min(best, order[start + k - 1] - order[start]);
        return best;
    }
}
