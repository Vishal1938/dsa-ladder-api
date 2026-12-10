import java.util.*;

class Solution {
    public long largestRectangle(int[] heights) {
        long best = 0;
        for (int i = 0; i < heights.length; i++) {  // spread out from every bar at its own height
            int left = i, right = i;
            while (left > 0 && heights[left - 1] >= heights[i]) left--;
            while (right + 1 < heights.length && heights[right + 1] >= heights[i]) right++;
            best = Math.max(best, (long) heights[i] * (right - left + 1));
        }
        return best;
    }
}
