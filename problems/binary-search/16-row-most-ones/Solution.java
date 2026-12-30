import java.util.*;

class Solution {
    public int[] rowMostOnes(int[][] grid) {
        int bestRow = 0, bestTaken = 0;
        for (int r = 0; r < grid.length; r++) {
            int lo = 0, hi = grid[r].length;
            while (lo < hi) {                                   // the first column holding a 1
                int mid = lo + (hi - lo) / 2;
                if (grid[r][mid] == 1) hi = mid;
                else lo = mid + 1;
            }
            int taken = grid[r].length - lo;
            if (taken > bestTaken) {                            // strictly greater, so a tie keeps the earlier row
                bestTaken = taken;
                bestRow = r;
            }
        }
        return new int[]{bestRow, bestTaken};
    }
}
