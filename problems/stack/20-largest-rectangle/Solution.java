import java.util.*;

class Solution {
    public long largestRectangle(int[] heights) {
        int n = heights.length;
        int[] stack = new int[n + 1];
        int size = 0;
        long best = 0;
        for (int i = 0; i <= n; i++) {
            int h = i == n ? -1 : heights[i];       // a sentinel shorter than everything flushes the stack
            while (size > 0 && heights[stack[size - 1]] >= h) {
                int bar = stack[--size];
                int left = size == 0 ? -1 : stack[size - 1];
                best = Math.max(best, (long) heights[bar] * (i - left - 1));
            }
            stack[size++] = i;
        }
        return best;
    }
}
