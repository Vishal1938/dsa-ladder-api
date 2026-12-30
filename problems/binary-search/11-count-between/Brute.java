import java.util.*;

class Solution {
    public int[] countBetween(int[] sorted, int[][] queries) {
        int[] out = new int[queries.length];
        for (int q = 0; q < queries.length; q++) {
            int inside = 0;
            for (int x : sorted) if (x >= queries[q][0] && x <= queries[q][1]) inside++;
            out[q] = inside;
        }
        return out;
    }
}
