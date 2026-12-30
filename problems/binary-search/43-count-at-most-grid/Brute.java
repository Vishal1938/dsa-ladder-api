import java.util.*;

class Solution {
    public long[] countAtMost(int[][] grid, int[] queries) {
        long[] out = new long[queries.length];
        for (int q = 0; q < queries.length; q++)
            for (int[] row : grid)                              // look at every seat for every question
                for (int price : row)
                    if (price <= queries[q]) out[q]++;
        return out;
    }
}
