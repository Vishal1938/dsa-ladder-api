import java.util.*;

class Solution {
    public int[] waterLevel(int[] heights) {
        int n = heights.length;
        int[] level = new int[n];
        for (int i = 0; i < n; i++) {                            // both sides scanned again for every position
            int left = 0, right = 0;
            for (int j = 0; j <= i; j++) left = Math.max(left, heights[j]);
            for (int j = i; j < n; j++) right = Math.max(right, heights[j]);
            level[i] = Math.min(left, right);
        }
        return level;
    }
}
