import java.util.*;

class Solution {
    public int maxEqualRows(int[][] bits) {
        Map<String, Integer> shapes = new HashMap<>();
        int best = 0;
        for (int[] row : bits) {
            int flip = row[0];                                   // read every row as though it began with 0,
            StringBuilder sb = new StringBuilder(row.length);    // so a row and its opposite share a key
            for (int bit : row) sb.append(bit ^ flip);
            best = Math.max(best, shapes.merge(sb.toString(), 1, Integer::sum));
        }
        return best;
    }
}
