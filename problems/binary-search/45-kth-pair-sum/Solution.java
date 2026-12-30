import java.util.*;

class Solution {
    public long kthPairSum(int[] a, int[] b, long k) {
        long lo = (long) a[0] + b[0];
        long hi = (long) a[a.length - 1] + b[b.length - 1];
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;                      // hi - lo is never negative, so this floors safely
            if (atMost(a, b, mid) >= k) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private long atMost(int[] a, int[] b, long limit) {
        long count = 0;
        int j = b.length - 1;
        for (int i = 0; i < a.length; i++) {                    // a only grows, so j never goes back up
            while (j >= 0 && (long) a[i] + b[j] > limit) j--;
            if (j < 0) break;
            count += j + 1;
        }
        return count;
    }
}
