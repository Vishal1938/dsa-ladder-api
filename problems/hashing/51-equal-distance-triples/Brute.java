import java.util.*;

class Solution {
    public long countEqualDistanceTriples(int[][] points) {
        int n = points.length;
        long triples = 0;
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++)
                for (int k = 0; k < n; k++) {
                    if (i == j || i == k || j == k) continue;
                    if (squared(points[i], points[j]) == squared(points[i], points[k])) triples++;
                }
        return triples;
    }

    private long squared(int[] p, int[] q) {
        long dx = p[0] - q[0], dy = p[1] - q[1];
        return dx * dx + dy * dy;
    }
}
