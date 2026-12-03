import java.util.*;

class Solution {
    public int countFoundGrid(int[][] grid, int[] targets) {
        int found = 0;
        for (int target : targets) {
            boolean here = false;
            for (int[] row : grid)
                for (int x : row) if (x == target) { here = true; break; }
            if (here) found++;
        }
        return found;
    }
}
