import java.util.*;

class Solution {
    public int[] mergeKArrays(int[][] arrays) {
        PriorityQueue<int[]> fronts = new PriorityQueue<>((p, q) ->
                Integer.compare(arrays[p[0]][p[1]], arrays[q[0]][q[1]]));
        int total = 0;
        for (int i = 0; i < arrays.length; i++) {
            total += arrays[i].length;
            if (arrays[i].length > 0) fronts.add(new int[]{i, 0});
        }
        int[] out = new int[total];
        int placed = 0;
        while (!fronts.isEmpty()) {
            int[] at = fronts.poll();
            out[placed++] = arrays[at[0]][at[1]];
            if (at[1] + 1 < arrays[at[0]].length) fronts.add(new int[]{at[0], at[1] + 1});
        }
        return out;
    }
}
