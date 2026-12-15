import java.util.*;

class Solution {
    public int minRefuelStops(int target, int startFuel, int[][] stations) {
        int[][] byPosition = stations.clone();
        Arrays.sort(byPosition, (p, q) -> Integer.compare(p[0], q[0]));
        long[] furthest = new long[byPosition.length + 1];       // furthest[s] = how far s stops can get you
        Arrays.fill(furthest, Long.MIN_VALUE);
        furthest[0] = startFuel;
        for (int i = 0; i < byPosition.length; i++)              // every station against every number of stops
            for (int stops = i; stops >= 0; stops--)
                if (furthest[stops] >= byPosition[i][0])
                    furthest[stops + 1] = Math.max(furthest[stops + 1], furthest[stops] + byPosition[i][1]);
        for (int stops = 0; stops < furthest.length; stops++) if (furthest[stops] >= target) return stops;
        return -1;
    }
}
