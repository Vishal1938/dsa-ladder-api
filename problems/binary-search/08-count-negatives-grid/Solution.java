import java.util.*;

class Solution {
    public int countNegatives(int[][] grid) {
        int rows = grid.length, cols = grid[0].length;
        int count = 0, boundary = cols - 1;         // last column still holding a non-negative value
        for (int r = 0; r < rows; r++) {
            while (boundary >= 0 && grid[r][boundary] < 0) boundary--;
            count += cols - 1 - boundary;
        }
        return count;
    }
}
