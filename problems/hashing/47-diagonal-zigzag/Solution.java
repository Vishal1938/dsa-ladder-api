import java.util.*;

class Solution {
    public int[] diagonalZigzag(int[][] grid) {
        int rows = grid.length, cols = grid[0].length;
        int[] out = new int[rows * cols];
        int at = 0;
        for (int d = 0; d <= rows + cols - 2; d++) {              // every cell of one diagonal has r + c == d
            int lowest = Math.min(d, rows - 1), highest = Math.max(0, d - cols + 1);
            if (d % 2 == 0)
                for (int r = lowest; r >= highest; r--) out[at++] = grid[r][d - r];   // up and to the right
            else
                for (int r = highest; r <= lowest; r++) out[at++] = grid[r][d - r];   // down and to the left
        }
        return out;
    }
}
