import java.util.*;

class Solution {
    public int[] fairSwap(int[] a, int[] b) {
        long sumA = 0, sumB = 0;
        for (int x : a) sumA += x;
        for (int y : b) sumB += y;
        long apart = sumA - sumB;
        if (apart % 2 != 0) return new int[0];                   // a swap always moves an even amount
        long step = apart / 2;                                   // the swap has to satisfy x - y == step
        Set<Long> inB = new HashSet<>();
        for (int y : b) inB.add((long) y);
        long bestX = Long.MAX_VALUE;
        for (int x : a) if (inB.contains(x - step)) bestX = Math.min(bestX, x);
        if (bestX == Long.MAX_VALUE) return new int[0];
        return new int[]{(int) bestX, (int) (bestX - step)};      // y follows from x, so the first rule decides
    }
}
