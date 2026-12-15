import java.util.*;

class Solution {
    public int furthestBuilding(int[] heights, int bricks, int ladders) {
        int best = 0;
        for (int reach = 1; reach < heights.length; reach++) {    // re-examine the whole route for every building
            List<Integer> climbs = new ArrayList<>();
            for (int i = 0; i < reach; i++) {
                int climb = heights[i + 1] - heights[i];
                if (climb > 0) climbs.add(climb);
            }
            climbs.sort(Comparator.reverseOrder());               // ladders go on the biggest climbs
            long needed = 0;
            for (int i = ladders; i < climbs.size(); i++) needed += climbs.get(i);
            if (needed <= bricks) best = reach;
        }
        return best;
    }
}
