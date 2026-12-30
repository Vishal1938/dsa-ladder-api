import java.util.*;

class Solution {
    public int kthSmallestGrid(int[][] grid, int k) {
        int rows = grid.length, cols = grid[0].length;
        int[] all = new int[rows * cols];
        int at = 0;
        for (int[] row : grid) for (int x : row) all[at++] = x;
        Arrays.sort(all);
        return all[k - 1];
    }
}
