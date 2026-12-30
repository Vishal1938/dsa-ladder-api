import java.util.*;

class Solution {
    public int maxAtIndex(int n, int index, long maxSum) {
        for (long peak = maxSum; peak >= 1; peak--) {           // try every height from the largest down
            long used = peak;
            for (long step = 1; step <= index; step++) used += Math.max(1, peak - step);
            for (long step = 1; step <= n - 1 - index; step++) used += Math.max(1, peak - step);
            if (used <= maxSum) return (int) peak;
        }
        return 1;
    }
}
