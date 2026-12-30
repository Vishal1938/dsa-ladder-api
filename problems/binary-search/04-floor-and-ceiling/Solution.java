import java.util.*;

class Solution {
    public int[][] floorCeil(int[] sorted, int[][] queries) {
        int[][] out = new int[queries.length][];
        for (int q = 0; q < queries.length; q++) {
            int want = queries[q][0];
            int lo = 0, hi = sorted.length;
            while (lo < hi) {                                   // the first index whose value is >= want
                int mid = lo + (hi - lo) / 2;
                if (sorted[mid] >= want) hi = mid;
                else lo = mid + 1;
            }
            int ceiling = lo < sorted.length ? lo : -1;
            // that index is the ceiling; the floor is it when exact, otherwise the slot before it
            int floor = lo < sorted.length && sorted[lo] == want ? lo : lo - 1;
            out[q] = new int[]{floor, ceiling};
        }
        return out;
    }
}
