import java.util.*;

class Solution {
    public long[][] apply2DAdds(int rows, int cols, int[][] updates) {
        long[][] grid = new long[rows][cols];
        for (int[] u : updates)                              // add v to every cell of every rectangle
            for (int r = u[0]; r <= u[2]; r++)
                for (int c = u[1]; c <= u[3]; c++) grid[r][c] += u[4];
        return grid;
    }
}
