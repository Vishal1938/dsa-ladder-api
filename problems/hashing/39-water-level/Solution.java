import java.util.*;

class Solution {
    public int[] waterLevel(int[] heights) {
        int n = heights.length;
        int[] level = new int[n];
        int tallest = 0;
        for (int i = 0; i < n; i++) {                            // the tallest bar at or left of i
            tallest = Math.max(tallest, heights[i]);
            level[i] = tallest;
        }
        tallest = 0;
        for (int i = n - 1; i >= 0; i--) {                       // against the tallest at or right of i
            tallest = Math.max(tallest, heights[i]);
            level[i] = Math.min(level[i], tallest);
        }
        return level;
    }
}
