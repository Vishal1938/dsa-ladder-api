import java.util.*;

class Solution {
    public int minRooms(int[][] meetings) {
        int rooms = 0;
        for (int[] at : meetings) {                          // count how many meetings cover each start time
            int busy = 0;
            for (int[] other : meetings) if (other[0] <= at[0] && at[0] < other[1]) busy++;
            rooms = Math.max(rooms, busy);
        }
        return rooms;
    }
}
