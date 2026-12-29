import java.util.*;

class Solution {
    public long countCrossPairs(int[] a, int[] b, int target) {
        long pairs = 0;
        for (int x : a)
            for (int y : b)
                if ((long) x + y == target) pairs++;
        return pairs;
    }
}
