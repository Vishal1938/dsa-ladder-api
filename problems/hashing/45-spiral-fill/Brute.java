import java.util.*;

class Solution {
    public int[][] spiralFill(int rows, int cols) {
        int[][] grid = new int[rows][cols];
        boolean[][] filled = new boolean[rows][cols];            // a whole second grid to remember where it has been
        int[] dr = {0, 1, 0, -1}, dc = {1, 0, -1, 0};
        int r = 0, c = 0, facing = 0;
        for (int next = 1; next <= rows * cols; next++) {
            grid[r][c] = next;
            filled[r][c] = true;
            int nr = r + dr[facing], nc = c + dc[facing];
            if (nr < 0 || nr >= rows || nc < 0 || nc >= cols || filled[nr][nc]) {
                facing = (facing + 1) % 4;                        // turn when the way ahead is blocked
                nr = r + dr[facing];
                nc = c + dc[facing];
            }
            r = nr;
            c = nc;
        }
        return grid;
    }
}
