import java.util.*;

class Solution {
    public long exactRoot(long x, int k) {
        for (long m = 1; m <= 1000000000L; m++) {                // try every candidate in turn
            long raised = 1;
            boolean over = false;
            for (int i = 0; i < k && !over; i++) {
                if (raised > x / m) over = true;
                else raised *= m;
                if (raised > x) over = true;
            }
            if (!over && raised == x) return m;
            if (over && m > 1) return -1;                        // past here every power only grows
        }
        return -1;
    }
}
