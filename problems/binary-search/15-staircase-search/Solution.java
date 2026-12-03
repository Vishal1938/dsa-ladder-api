import java.util.*;

class Solution {
    public int countFoundGrid(int[][] grid, int[] targets) {
        int rows = grid.length, cols = grid[0].length, found = 0;
        for (int target : targets) {
            int r = 0, c = cols - 1;                 // top-right corner
            while (r < rows && c >= 0) {
                if (grid[r][c] == target) { found++; break; }
                if (grid[r][c] > target) c--;        // this whole column is too large
                else r++;                            // this whole row is too small
            }
        }
        return found;
    }
}
