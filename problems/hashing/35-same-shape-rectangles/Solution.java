import java.util.*;

class Solution {
    public long sameShapePairs(int[][] rects) {
        Map<Long, Integer> shapes = new HashMap<>();
        long pairs = 0;
        for (int[] rect : rects) {
            int g = gcd(rect[0], rect[1]);                       // the smallest frame of this shape
            long key = ((long) (rect[0] / g) << 32) | (rect[1] / g);
            int seen = shapes.getOrDefault(key, 0);
            pairs += seen;
            shapes.put(key, seen + 1);
        }
        return pairs;
    }

    private int gcd(int a, int b) {
        while (b != 0) {
            int t = a % b;
            a = b;
            b = t;
        }
        return a;
    }
}
