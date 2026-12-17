import java.util.*;

class Solution {
    public int[] countMarked(char[][] grid, int[][] queries) {
        int rows = grid.length, cols = grid[0].length;
        int[][] prefix = new int[rows + 1][cols + 1];        // taken seats in the rectangle from the top-left
        for (int r = 0; r < rows; r++)
            for (int c = 0; c < cols; c++)
                prefix[r + 1][c + 1] = prefix[r][c + 1] + prefix[r + 1][c] - prefix[r][c]
                        + (grid[r][c] == '#' ? 1 : 0);
        int[] answer = new int[queries.length];
        for (int j = 0; j < queries.length; j++) {
            int r1 = queries[j][0], c1 = queries[j][1], r2 = queries[j][2], c2 = queries[j][3];
            answer[j] = prefix[r2 + 1][c2 + 1] - prefix[r1][c2 + 1] - prefix[r2 + 1][c1] + prefix[r1][c1];
        }
        return answer;
    }
}
