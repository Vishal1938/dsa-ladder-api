import java.util.*;

class Solution {
    public int[] rowMostOnes(int[][] grid) {
        int bestRow = 0, bestTaken = 0;
        for (int r = 0; r < grid.length; r++) {
            int taken = 0;
            for (int c = 0; c < grid[r].length; c++) taken += grid[r][c];   // count the row seat by seat
            if (taken > bestTaken) {
                bestTaken = taken;
                bestRow = r;
            }
        }
        return new int[]{bestRow, bestTaken};
    }
}
