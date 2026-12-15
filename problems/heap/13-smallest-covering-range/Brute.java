import java.util.*;

class Solution {
    public int[] smallestRange(int[][] lists) {
        int[] best = null;
        for (int[] list : lists)                                 // try every reading as the start of the window
            for (int start : list) {
                long end = Long.MIN_VALUE;
                boolean covers = true;
                for (int[] other : lists) {
                    long nearest = Long.MAX_VALUE;               // and search every list for its first reading at or after it
                    for (int value : other) if (value >= start && value < nearest) nearest = value;
                    if (nearest == Long.MAX_VALUE) {
                        covers = false;
                        break;
                    }
                    end = Math.max(end, nearest);
                }
                if (!covers) continue;
                long width = end - start;
                if (best == null || width < (long) best[1] - best[0]
                        || (width == (long) best[1] - best[0] && start < best[0]))
                    best = new int[]{start, (int) end};
            }
        return best;
    }
}
