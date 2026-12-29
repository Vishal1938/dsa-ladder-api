import java.util.*;

class Solution {
    public int[] diagonalZigzag(int[][] grid) {
        int rows = grid.length, cols = grid[0].length;
        List<List<Integer>> diagonals = new ArrayList<>();        // every diagonal collected in a list first
        for (int d = 0; d <= rows + cols - 2; d++) diagonals.add(new ArrayList<>());
        for (int r = 0; r < rows; r++)
            for (int c = 0; c < cols; c++) diagonals.get(r + c).add(grid[r][c]);
        int[] out = new int[rows * cols];
        int at = 0;
        for (int d = 0; d < diagonals.size(); d++) {
            List<Integer> cells = diagonals.get(d);
            if (d % 2 == 0) Collections.reverse(cells);           // the even diagonals run the other way
            for (int x : cells) out[at++] = x;
        }
        return out;
    }
}
