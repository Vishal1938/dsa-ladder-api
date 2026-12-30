import java.util.*;

class Solution {
    public int kthMissing(int[] sorted, int k) {
        int at = 0, found = 0;
        for (int v = 1; ; v++) {                                 // count upwards through every number
            if (at < sorted.length && sorted[at] == v) at++;
            else if (++found == k) return v;
        }
    }
}
