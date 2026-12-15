import java.util.*;

class Solution {
    public int[] cpuOrder(int[][] tasks) {
        int[][] byArrival = new int[tasks.length][];             // {arrival, duration, position}
        for (int i = 0; i < tasks.length; i++) byArrival[i] = new int[]{tasks[i][0], tasks[i][1], i};
        Arrays.sort(byArrival, (p, q) -> Integer.compare(p[0], q[0]));
        PriorityQueue<int[]> waiting = new PriorityQueue<>((p, q) ->
                p[1] != q[1] ? Integer.compare(p[1], q[1]) : Integer.compare(p[2], q[2]));
        int[] out = new int[tasks.length];
        long now = 0;
        int next = 0, started = 0;
        while (started < tasks.length) {
            while (next < tasks.length && byArrival[next][0] <= now) waiting.add(byArrival[next++]);
            if (waiting.isEmpty()) {
                now = byArrival[next][0];                        // idle: jump to the next arrival
                continue;
            }
            int[] pick = waiting.poll();
            out[started++] = pick[2];
            now += pick[1];
        }
        return out;
    }
}
