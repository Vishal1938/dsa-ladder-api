import java.util.*;

class Solution {
    public int longestMountain(int[] heights) {
        int n = heights.length, best = 0, i = 1;
        while (i < n - 1) {
            if (heights[i - 1] < heights[i] && heights[i] > heights[i + 1]) {    // a peak
                int left = i - 1, right = i + 1;
                while (left > 0 && heights[left - 1] < heights[left]) left--;
                while (right < n - 1 && heights[right] > heights[right + 1]) right++;
                best = Math.max(best, right - left + 1);
                i = right;                                        // nothing inside this ridge starts another
            } else i++;
        }
        return best;
    }
}
