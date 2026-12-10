import java.util.*;

class Solution {
    public int carFleets(int target, int[] position, int[] speed) {
        int n = position.length;
        Integer[] order = new Integer[n];
        for (int i = 0; i < n; i++) order[i] = i;
        Arrays.sort(order, (a, b) -> position[b] - position[a]);   // nearest the finish first
        int fleets = 0;
        long leadGap = 0, leadSpeed = 1;                           // arrival time of the fleet ahead, as a fraction
        for (int k = 0; k < n; k++) {
            int i = order[k];
            long gap = target - position[i], sp = speed[i];
            // this car catches the fleet ahead when gap / sp <= leadGap / leadSpeed
            if (fleets > 0 && gap * leadSpeed <= leadGap * sp) continue;
            fleets++;
            leadGap = gap;
            leadSpeed = sp;
        }
        return fleets;
    }
}
