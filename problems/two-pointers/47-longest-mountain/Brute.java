import java.util.*;

class Solution {
    public int longestMountain(int[] heights) {
        int best = 0;
        for (int start = 0; start < heights.length; start++)      // test the shape of every stretch
            for (int end = start + 2; end < heights.length; end++)
                if (isRidge(heights, start, end)) best = Math.max(best, end - start + 1);
        return best;
    }

    private boolean isRidge(int[] h, int start, int end) {
        int k = start;
        while (k < end && h[k] < h[k + 1]) k++;
        if (k == start || k == end) return false;                 // it must climb, and must not climb throughout
        while (k < end && h[k] > h[k + 1]) k++;
        return k == end;
    }
}
