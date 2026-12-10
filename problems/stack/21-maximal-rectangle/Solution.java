import java.util.*;

class Solution {
    public int maximalRectangle(char[][] grid) {
        int rows = grid.length, cols = grid[0].length;
        int[] heights = new int[cols];
        long best = 0;
        for (char[] row : grid) {
            for (int c = 0; c < cols; c++) heights[c] = row[c] == '1' ? heights[c] + 1 : 0;
            best = Math.max(best, skyline(heights));
        }
        return (int) best;
    }

    /** Largest rectangle under these heights, exactly as in the previous rung. */
    private long skyline(int[] heights) {
        int n = heights.length;
        int[] stack = new int[n + 1];
        int size = 0;
        long best = 0;
        for (int i = 0; i <= n; i++) {
            int h = i == n ? -1 : heights[i];
            while (size > 0 && heights[stack[size - 1]] >= h) {
                int bar = stack[--size];
                int left = size == 0 ? -1 : stack[size - 1];
                best = Math.max(best, (long) heights[bar] * (i - left - 1));
            }
            stack[size++] = i;
        }
        return best;
    }
}
