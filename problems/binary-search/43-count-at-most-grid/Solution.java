import java.util.*;

class Solution {
    public long[] countAtMost(int[][] grid, int[] queries) {
        int rows = grid.length, cols = grid[0].length;
        long[] out = new long[queries.length];
        for (int q = 0; q < queries.length; q++) {
            long count = 0;
            int r = rows - 1, c = 0;                            // start in the bottom-left corner
            while (r >= 0 && c < cols) {
                if (grid[r][c] <= queries[q]) {
                    count += r + 1;                             // this column is cheap enough all the way up
                    c++;
                } else r--;
            }
            out[q] = count;
        }
        return out;
    }
}
