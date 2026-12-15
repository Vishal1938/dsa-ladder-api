import java.util.*;

class Solution {
    public int[] cpuOrder(int[][] tasks) {
        boolean[] started = new boolean[tasks.length];
        int[] out = new int[tasks.length];
        long now = 0;
        for (int placed = 0; placed < tasks.length; ) {
            int pick = -1;                                       // look through every job at every decision
            for (int i = 0; i < tasks.length; i++) {
                if (started[i] || tasks[i][0] > now) continue;
                if (pick < 0 || tasks[i][1] < tasks[pick][1]) pick = i;
            }
            if (pick < 0) {
                long soonest = Long.MAX_VALUE;
                for (int i = 0; i < tasks.length; i++) if (!started[i]) soonest = Math.min(soonest, tasks[i][0]);
                now = soonest;
                continue;
            }
            started[pick] = true;
            out[placed++] = pick;
            now += tasks[pick][1];
        }
        return out;
    }
}
