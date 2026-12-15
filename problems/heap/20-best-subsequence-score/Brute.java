import java.util.*;

class Solution {
    public long maxScore(int[] a, int[] b, int k) {
        return best(a, b, k, 0, 0, Long.MAX_VALUE, 0);           // try every choice of k positions
    }

    private long best(int[] a, int[] b, int k, int at, long sum, long smallest, int taken) {
        if (taken == k) return sum * smallest;
        if (at == a.length) return 0;
        long skip = best(a, b, k, at + 1, sum, smallest, taken);
        long take = best(a, b, k, at + 1, sum + a[at], Math.min(smallest, b[at]), taken + 1);
        return Math.max(skip, take);
    }
}
