import java.util.*;

class Solution {
    public int minBagLimit(int[] bags, long splits) {
        int lo = 1, hi = 1;
        for (int b : bags) hi = Math.max(hi, b);
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (fits(bags, mid, splits)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private boolean fits(int[] bags, int limit, long splits) {
        long needed = 0;
        for (int b : bags) {
            needed += (b - 1) / limit;                          // a sack of b needs this many cuts
            if (needed > splits) return false;
        }
        return true;
    }
}
