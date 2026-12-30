import java.util.*;

class Solution {
    public int[] closestValues(int[] sorted, int[] queries) {
        int[] out = new int[queries.length];
        for (int q = 0; q < queries.length; q++) {
            long best = Long.MAX_VALUE;
            for (int x : sorted) {                              // weigh up every stocked size, every time
                long gap = Math.abs((long) x - queries[q]);
                if (gap < best || (gap == best && x < out[q])) {
                    best = gap;
                    out[q] = x;
                }
            }
        }
        return out;
    }
}
