import java.util.*;

class Solution {
    public int kthMissing(int[] sorted, int k) {
        int lo = 0, hi = sorted.length;
        while (lo < hi) {                                       // the first index with k or more gaps before it
            int mid = lo + (hi - lo) / 2;
            if (sorted[mid] - mid - 1 >= k) hi = mid;
            else lo = mid + 1;
        }
        // lo numbers were issued below the answer, so the k-th gap is k places past them
        return lo + k;
    }
}
