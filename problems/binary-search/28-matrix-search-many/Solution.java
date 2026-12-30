import java.util.*;

class Solution {
    public int countFound(int[][] matrix, int[] targets) {
        int rows = matrix.length, cols = matrix[0].length, found = 0;
        for (int target : targets) {
            int lo = 0, hi = rows * cols - 1;
            while (lo <= hi) {
                int mid = lo + (hi - lo) / 2;
                int value = matrix[mid / cols][mid % cols];
                if (value == target) { found++; break; }
                if (value < target) lo = mid + 1;
                else hi = mid - 1;
            }
        }
        return found;
    }
}
