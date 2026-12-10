import java.util.*;

class Solution {
    public int carFleets(int target, int[] position, int[] speed) {
        int n = position.length, fleets = 0;
        for (int i = 0; i < n; i++) {
            // a car leads a fleet when it is slower to arrive than every car ahead of it
            boolean leads = true;
            for (int j = 0; j < n && leads; j++) {
                if (position[j] <= position[i]) continue;          // not ahead
                long gapI = target - position[i], gapJ = target - position[j];
                if (gapI * speed[j] <= gapJ * speed[i]) leads = false;
            }
            if (leads) fleets++;
        }
        return fleets;
    }
}
