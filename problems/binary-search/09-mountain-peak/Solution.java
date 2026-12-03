import java.util.*;

class Solution {
    public int peakIndex(int[] mountain) {
        int lo = 0, hi = mountain.length - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (mountain[mid] < mountain[mid + 1]) lo = mid + 1;   // still climbing
            else hi = mid;
        }
        return lo;
    }
}
