import java.util.*;

class Solution {
    public int[] closestPairSum(int[] sorted, int target) {
        int left = 0, right = sorted.length - 1;
        long bestGap = Long.MAX_VALUE, bestSum = 0;
        int bestA = 0, bestB = 0;
        while (left < right) {
            long sum = (long) sorted[left] + sorted[right];
            long gap = Math.abs(sum - target);
            // closest first, then the smaller total, then the smaller first value
            if (gap < bestGap || (gap == bestGap && (sum < bestSum
                    || (sum == bestSum && sorted[left] < bestA)))) {
                bestGap = gap;
                bestSum = sum;
                bestA = sorted[left];
                bestB = sorted[right];
            }
            if (sum == target) break;
            if (sum < target) left++;
            else right--;
        }
        return new int[]{bestA, bestB};
    }
}
