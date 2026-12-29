import java.util.*;

class Solution {
    public long sameShapePairs(int[][] rects) {
        long pairs = 0;
        for (int i = 0; i < rects.length; i++)
            for (int j = i + 1; j < rects.length; j++)
                // w1 / h1 == w2 / h2, cross-multiplied so nothing is ever divided
                if ((long) rects[i][0] * rects[j][1] == (long) rects[j][0] * rects[i][1]) pairs++;
        return pairs;
    }
}
