import java.util.*;

class Solution {
    public int[] closestPairSum(int[] sorted, int target) {
        long bestGap = Long.MAX_VALUE, bestSum = 0;
        int bestA = 0, bestB = 0;
        for (int i = 0; i < sorted.length; i++)
            for (int j = i + 1; j < sorted.length; j++) {
                long sum = (long) sorted[i] + sorted[j];
                long gap = Math.abs(sum - target);
                if (gap < bestGap || (gap == bestGap && (sum < bestSum
                        || (sum == bestSum && sorted[i] < bestA)))) {
                    bestGap = gap;
                    bestSum = sum;
                    bestA = sorted[i];
                    bestB = sorted[j];
                }
            }
        return new int[]{bestA, bestB};
    }
}
