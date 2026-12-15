import java.util.*;

class Solution {
    public long maxCapital(int k, int w, int[] profits, int[] capital) {
        boolean[] financed = new boolean[profits.length];
        long have = w;
        for (int round = 0; round < k; round++) {
            int pick = -1;                                        // look through every project in every round
            for (int i = 0; i < profits.length; i++) {
                if (financed[i] || capital[i] > have) continue;
                if (pick < 0 || profits[i] > profits[pick]) pick = i;
            }
            if (pick < 0) break;
            financed[pick] = true;
            have += profits[pick];
        }
        return have;
    }
}
