import java.util.*;

class Solution {
    public int maximalRectangle(char[][] grid) {
        int rows = grid.length, cols = grid[0].length, best = 0;
        for (int top = 0; top < rows; top++)
            for (int left = 0; left < cols; left++) {
                if (grid[top][left] != '1') continue;
                for (int bottom = top; bottom < rows; bottom++)
                    for (int right = left; right < cols; right++) {
                        boolean allFree = true;     // check every square of this rectangle
                        for (int r = top; r <= bottom && allFree; r++)
                            for (int c = left; c <= right && allFree; c++)
                                if (grid[r][c] != '1') allFree = false;
                        if (!allFree) break;
                        best = Math.max(best, (bottom - top + 1) * (right - left + 1));
                    }
            }
        return best;
    }
}
