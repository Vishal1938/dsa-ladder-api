import java.util.*;

class Solution {
    public int busiestRoom(int n, int[][] meetings) {
        int[][] byStart = meetings.clone();
        Arrays.sort(byStart, (p, q) -> Integer.compare(p[0], q[0]));
        PriorityQueue<Integer> free = new PriorityQueue<>();
        for (int room = 0; room < n; room++) free.add(room);
        PriorityQueue<long[]> busy = new PriorityQueue<>((p, q) ->
                p[0] != q[0] ? Long.compare(p[0], q[0]) : Long.compare(p[1], q[1]));
        int[] held = new int[n];
        for (int[] booking : byStart) {
            long start = booking[0], end = booking[1];
            while (!busy.isEmpty() && busy.peek()[0] <= start) free.add((int) busy.poll()[1]);
            int room;
            if (!free.isEmpty()) {
                room = free.poll();
                busy.add(new long[]{end, room});
            } else {
                long[] soonest = busy.poll();                    // wait, then run the full length anyway
                room = (int) soonest[1];
                busy.add(new long[]{soonest[0] + (end - start), room});
            }
            held[room]++;
        }
        int best = 0;
        for (int room = 1; room < n; room++) if (held[room] > held[best]) best = room;
        return best;
    }
}
