import java.util.*;

class Solution {
    public int singleInPairs(int[] sorted) {
        int lo = 0, hi = sorted.length - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (mid % 2 == 1) mid--;                 // look at the start of a would-be pair
            if (sorted[mid] == sorted[mid + 1]) lo = mid + 2;
            else hi = mid;
        }
        return sorted[lo];
    }
}
