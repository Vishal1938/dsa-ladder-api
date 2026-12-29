import java.util.*;

class Solution {
    public int[] kClosest(int[] sorted, int k, int x) {
        int left = 0, right = sorted.length - 1;
        while (right - left + 1 > k) {
            // on a tie the larger value is the further one, so it is the one that goes
            if ((long) x - sorted[left] > (long) sorted[right] - x) left++;
            else right--;
        }
        return Arrays.copyOfRange(sorted, left, right + 1);
    }
}
