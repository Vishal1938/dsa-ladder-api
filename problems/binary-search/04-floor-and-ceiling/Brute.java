import java.util.*;

class Solution {
    public int[][] floorCeil(int[] sorted, int[][] queries) {
        int[][] out = new int[queries.length][];
        for (int q = 0; q < queries.length; q++) {
            int want = queries[q][0], floor = -1, ceiling = -1;
            for (int i = 0; i < sorted.length; i++) {           // scan the whole rack for every request
                if (sorted[i] <= want) floor = i;
                if (sorted[i] >= want && ceiling < 0) ceiling = i;
            }
            out[q] = new int[]{floor, ceiling};
        }
        return out;
    }
}
