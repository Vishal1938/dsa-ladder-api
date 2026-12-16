import java.util.*;

class Solution {
    public long brightestPosition(int[][] lamps) {
        // the brightest spot can be taken to start at some lamp's left edge, so test each of those
        long best = -1, where = 0;
        for (int[] candidate : lamps) {
            long position = (long) candidate[0] - candidate[1];
            long lit = 0;
            for (int[] lamp : lamps)
                if ((long) lamp[0] - lamp[1] <= position && position <= (long) lamp[0] + lamp[1]) lit++;
            if (lit > best || (lit == best && position < where)) {
                best = lit;
                where = position;
            }
        }
        return where;
    }
}
