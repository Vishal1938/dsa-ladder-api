import java.util.*;

class Solution {
    public long countPairsWithSum(int[] sorted, int target) {
        long pairs = 0;
        int left = 0, right = sorted.length - 1;
        while (left < right) {
            long sum = (long) sorted[left] + sorted[right];
            if (sum < target) left++;
            else if (sum > target) right--;
            else if (sorted[left] == sorted[right]) {
                long many = right - left + 1;                // one single run: any two of them pair up
                pairs += many * (many - 1) / 2;
                break;
            } else {
                int low = sorted[left], high = sorted[right];
                long lows = 0, highs = 0;
                while (left <= right && sorted[left] == low) {
                    left++;
                    lows++;
                }
                while (right >= left && sorted[right] == high) {
                    right--;
                    highs++;
                }
                pairs += lows * highs;                       // every copy of one against every copy of the other
            }
        }
        return pairs;
    }
}
