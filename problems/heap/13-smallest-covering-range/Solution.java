import java.util.*;

class Solution {
    public int[] smallestRange(int[][] lists) {
        PriorityQueue<int[]> heap = new PriorityQueue<>((p, q) ->
                Integer.compare(lists[p[0]][p[1]], lists[q[0]][q[1]]));
        long largest = Long.MIN_VALUE;
        for (int i = 0; i < lists.length; i++) {
            heap.add(new int[]{i, 0});
            largest = Math.max(largest, lists[i][0]);
        }
        int[] best = null;
        while (true) {
            int[] at = heap.poll();
            long smallest = lists[at[0]][at[1]];
            // the window only ever starts later from here on, so the first of an equal width is the one to keep
            if (best == null || largest - smallest < (long) best[1] - best[0]) best = new int[]{(int) smallest, (int) largest};
            if (at[1] + 1 == lists[at[0]].length) return best;   // that sensor is used up: no window can follow
            at[1]++;
            largest = Math.max(largest, lists[at[0]][at[1]]);
            heap.add(at);
        }
    }
}
