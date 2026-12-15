import java.util.*;

class Solution {
    public int busiestRoom(int n, int[][] meetings) {
        int[][] byStart = meetings.clone();
        Arrays.sort(byStart, (p, q) -> Integer.compare(p[0], q[0]));
        long[] freeFrom = new long[n];
        int[] held = new int[n];
        for (int[] booking : byStart) {
            int pick = -1;                                       // walk all n rooms for every booking
            for (int room = 0; room < n; room++) if (freeFrom[room] <= booking[0] && pick < 0) pick = room;
            if (pick >= 0) {
                freeFrom[pick] = booking[1];
            } else {
                for (int room = 0; room < n; room++) if (pick < 0 || freeFrom[room] < freeFrom[pick]) pick = room;
                freeFrom[pick] += booking[1] - booking[0];
            }
            held[pick]++;
        }
        int best = 0;
        for (int room = 1; room < n; room++) if (held[room] > held[best]) best = room;
        return best;
    }
}
