import java.util.*;

class Solution {
    public long bestSquareSum(int[][] grid, int k) {
        int rows = grid.length, cols = grid[0].length;
        long[][] prefix = new long[rows + 1][cols + 1];
        for (int r = 0; r < rows; r++)
            for (int c = 0; c < cols; c++)
                prefix[r + 1][c + 1] = prefix[r][c + 1] + prefix[r + 1][c] - prefix[r][c] + grid[r][c];
        long best = Long.MIN_VALUE;
        for (int r = 0; r + k <= rows; r++)
            for (int c = 0; c + k <= cols; c++)              // one lookup per block, whatever k is
                best = Math.max(best, prefix[r + k][c + k] - prefix[r][c + k] - prefix[r + k][c] + prefix[r][c]);
        return best;
    }
}
