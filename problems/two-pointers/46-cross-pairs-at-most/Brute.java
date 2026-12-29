import java.util.*;

class Solution {
    public long countCrossAtMost(int[] a, int[] b, long t) {
        long pairs = 0;
        for (int x : a)
            for (int y : b)
                if ((long) x + y <= t) pairs++;
        return pairs;
    }
}
