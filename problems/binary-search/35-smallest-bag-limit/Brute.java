import java.util.*;

class Solution {
    public int minBagLimit(int[] bags, long splits) {
        int biggest = 1;
        for (int b : bags) biggest = Math.max(biggest, b);
        for (int limit = 1; limit <= biggest; limit++) {        // try every limit from the smallest up
            long needed = 0;
            for (int b : bags) needed += (b - 1) / limit;
            if (needed <= splits) return limit;
        }
        return biggest;
    }
}
