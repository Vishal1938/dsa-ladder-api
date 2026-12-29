import java.util.*;

class Solution {
    public int[] fairSwap(int[] a, int[] b) {
        long sumA = 0, sumB = 0;
        for (int x : a) sumA += x;
        for (int y : b) sumB += y;
        int[] best = new int[0];
        for (int x : a)
            for (int y : b)                                      // try the swap outright, every way round
                if (sumA - x + y == sumB - y + x
                        && (best.length == 0 || x < best[0] || (x == best[0] && y < best[1])))
                    best = new int[]{x, y};
        return best;
    }
}
