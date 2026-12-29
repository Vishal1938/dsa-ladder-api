import java.util.*;

class Solution {
    public int[][] intervalUnion(int[][] a, int[][] b) {
        List<int[]> all = new ArrayList<>();                      // pile both lists up and sort from scratch
        for (int[] p : a) all.add(new int[]{p[0], p[1]});
        for (int[] p : b) all.add(new int[]{p[0], p[1]});
        all.sort((p, q) -> Integer.compare(p[0], q[0]));
        List<int[]> out = new ArrayList<>();
        for (int[] p : all) {
            if (!out.isEmpty() && p[0] <= out.get(out.size() - 1)[1]) {
                int[] last = out.get(out.size() - 1);
                last[1] = Math.max(last[1], p[1]);
            } else out.add(p);
        }
        return out.toArray(new int[0][]);
    }
}
