import java.util.*;

class Solution {
    public int kthSmallestGrid(int[][] grid, int k) {
        int rows = grid.length, cols = grid[0].length;
        int lo = grid[0][0], hi = grid[rows - 1][cols - 1];
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (countAtMost(grid, mid) >= k) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    /** Entries <= value, found by walking the staircase from the bottom-left corner. */
    private int countAtMost(int[][] grid, int value) {
        int rows = grid.length, cols = grid[0].length;
        int count = 0, c = 0;
        for (int r = rows - 1; r >= 0; r--) {
            while (c < cols && grid[r][c] <= value) c++;
            count += c;
        }
        return count;
    }
}
