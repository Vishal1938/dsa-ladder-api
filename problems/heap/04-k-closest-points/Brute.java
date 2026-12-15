import java.util.*;

class Solution {
    public int[][] kClosest(int[][] points, int k) {
        int[][] sorted = points.clone();                         // order the whole list and cut the front off
        Arrays.sort(sorted, (p, q) -> {
            long dp = (long) p[0] * p[0] + (long) p[1] * p[1], dq = (long) q[0] * q[0] + (long) q[1] * q[1];
            if (dp != dq) return Long.compare(dp, dq);
            if (p[0] != q[0]) return Integer.compare(p[0], q[0]);
            return Integer.compare(p[1], q[1]);
        });
        return Arrays.copyOf(sorted, k);
    }
}
