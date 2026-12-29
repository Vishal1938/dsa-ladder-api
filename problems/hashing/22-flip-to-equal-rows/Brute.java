import java.util.*;

class Solution {
    public int maxEqualRows(int[][] bits) {
        int best = 0;
        for (int[] row : bits) {
            int together = 0;
            for (int[] other : bits) {                           // compare this row against every other row
                boolean same = true, opposite = true;
                for (int c = 0; c < row.length; c++) {
                    if (row[c] != other[c]) same = false;
                    else opposite = false;
                }
                if (same || opposite) together++;
            }
            best = Math.max(best, together);
        }
        return best;
    }
}
