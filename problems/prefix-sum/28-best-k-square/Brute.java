import java.util.*;

class Solution {
    public long bestSquareSum(int[][] grid, int k) {
        int rows = grid.length, cols = grid[0].length;
        long best = Long.MIN_VALUE;
        for (int r = 0; r + k <= rows; r++)
            for (int c = 0; c + k <= cols; c++) {            // add every cell of every block again
                long sum = 0;
                for (int dr = 0; dr < k; dr++)
                    for (int dc = 0; dc < k; dc++) sum += grid[r + dr][c + dc];
                best = Math.max(best, sum);
            }
        return best;
    }
}
