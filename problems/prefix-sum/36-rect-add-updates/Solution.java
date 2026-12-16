import java.util.*;

class Solution {
    public long[][] apply2DAdds(int rows, int cols, int[][] updates) {
        long[][] delta = new long[rows + 1][cols + 1];
        for (int[] u : updates) {
            int r1 = u[0], c1 = u[1], r2 = u[2], c2 = u[3], v = u[4];
            delta[r1][c1] += v;                              // four corners: the add, and the overshoot undone
            delta[r1][c2 + 1] -= v;
            delta[r2 + 1][c1] -= v;
            delta[r2 + 1][c2 + 1] += v;
        }
        long[][] grid = new long[rows][cols];
        for (int r = 0; r < rows; r++)
            for (int c = 0; c < cols; c++) {                 // one prefix pass across, one down, in the same sweep
                long up = r > 0 ? grid[r - 1][c] : 0;
                long left = c > 0 ? grid[r][c - 1] : 0;
                long corner = r > 0 && c > 0 ? grid[r - 1][c - 1] : 0;
                grid[r][c] = delta[r][c] + up + left - corner;
            }
        return grid;
    }
}
