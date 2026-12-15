import java.util.*;

class Solution {
    public int furthestBuilding(int[] heights, int bricks, int ladders) {
        PriorityQueue<Integer> laddered = new PriorityQueue<>();  // the climbs ladders are on, smallest on top
        long left = bricks;
        for (int i = 0; i + 1 < heights.length; i++) {
            int climb = heights[i + 1] - heights[i];
            if (climb <= 0) continue;
            laddered.add(climb);
            if (laddered.size() > ladders) {
                left -= laddered.poll();                          // the smallest laddered climb takes bricks instead
                if (left < 0) return i;
            }
        }
        return heights.length - 1;
    }
}
