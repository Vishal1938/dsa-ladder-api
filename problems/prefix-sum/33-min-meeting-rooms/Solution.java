import java.util.*;

class Solution {
    public int minRooms(int[][] meetings) {
        int n = meetings.length;
        int[] starts = new int[n], ends = new int[n];
        for (int i = 0; i < n; i++) {
            starts[i] = meetings[i][0];
            ends[i] = meetings[i][1];
        }
        Arrays.sort(starts);
        Arrays.sort(ends);
        int rooms = 0, busy = 0, closing = 0;
        for (int opening = 0; opening < n; opening++) {
            while (ends[closing] <= starts[opening]) {       // a room freed exactly now can be reused
                closing++;
                busy--;
            }
            busy++;
            rooms = Math.max(rooms, busy);
        }
        return rooms;
    }
}
