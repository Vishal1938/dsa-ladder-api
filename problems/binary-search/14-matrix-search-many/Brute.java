import java.util.*;

class Solution {
    public int countFound(int[][] matrix, int[] targets) {
        int found = 0;
        for (int target : targets) {
            boolean here = false;
            for (int[] row : matrix)
                for (int x : row) if (x == target) { here = true; break; }
            if (here) found++;
        }
        return found;
    }
}
