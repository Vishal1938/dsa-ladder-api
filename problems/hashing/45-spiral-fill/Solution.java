import java.util.*;

class Solution {
    public int[][] spiralFill(int rows, int cols) {
        int[][] grid = new int[rows][cols];
        int top = 0, bottom = rows - 1, left = 0, right = cols - 1, next = 1;
        while (top <= bottom && left <= right) {
            for (int c = left; c <= right; c++) grid[top][c] = next++;
            top++;
            for (int r = top; r <= bottom; r++) grid[r][right] = next++;
            right--;
            if (top <= bottom) {                                 // only if a bottom row is still left over
                for (int c = right; c >= left; c--) grid[bottom][c] = next++;
                bottom--;
            }
            if (left <= right) {                                 // and only if a first column is
                for (int r = bottom; r >= top; r--) grid[r][left] = next++;
                left++;
            }
        }
        return grid;
    }
}
