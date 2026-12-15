import java.util.*;

class Solution {
    public int[][] kClosest(int[][] points, int k) {
        // farthest of the k kept on top, so one poll drops the site that can no longer belong
        PriorityQueue<int[]> kept = new PriorityQueue<>((p, q) -> compare(q, p));
        for (int[] point : points) {
            kept.add(point);
            if (kept.size() > k) kept.poll();
        }
        int[][] out = kept.toArray(new int[0][]);
        Arrays.sort(out, (p, q) -> compare(p, q));
        return out;
    }

    /** By squared distance, then x, then y. */
    private int compare(int[] p, int[] q) {
        long dp = (long) p[0] * p[0] + (long) p[1] * p[1], dq = (long) q[0] * q[0] + (long) q[1] * q[1];
        if (dp != dq) return Long.compare(dp, dq);
        if (p[0] != q[0]) return Integer.compare(p[0], q[0]);
        return Integer.compare(p[1], q[1]);
    }
}
