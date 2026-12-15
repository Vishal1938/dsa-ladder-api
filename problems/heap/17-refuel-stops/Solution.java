import java.util.*;

class Solution {
    public int minRefuelStops(int target, int startFuel, int[][] stations) {
        int[][] byPosition = stations.clone();
        Arrays.sort(byPosition, (p, q) -> Integer.compare(p[0], q[0]));
        PriorityQueue<Integer> passed = new PriorityQueue<>(Comparator.reverseOrder());
        long reach = startFuel;
        int stops = 0, next = 0;
        while (reach < target) {
            while (next < byPosition.length && byPosition[next][0] <= reach) passed.add(byPosition[next++][1]);
            if (passed.isEmpty()) return -1;                     // stuck, with nothing left to have used
            reach += passed.poll();
            stops++;
        }
        return stops;
    }
}
