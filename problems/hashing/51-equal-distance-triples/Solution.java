import java.util.*;

class Solution {
    public long countEqualDistanceTriples(int[][] points) {
        long triples = 0;
        Map<Long, Integer> atDistance = new HashMap<>();
        for (int i = 0; i < points.length; i++) {
            atDistance.clear();
            for (int j = 0; j < points.length; j++) {
                if (i == j) continue;
                long dx = points[i][0] - points[j][0], dy = points[i][1] - points[j][1];
                atDistance.merge(dx * dx + dy * dy, 1, Integer::sum);   // the square stays a whole number
            }
            // m markers at one distance can be picked as the second and third of the triple m * (m - 1) ways
            for (int many : atDistance.values()) triples += (long) many * (many - 1);
        }
        return triples;
    }
}
