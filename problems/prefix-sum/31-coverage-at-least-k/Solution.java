import java.util.*;

class Solution {
    public int coveredAtLeastK(int n, int[][] paints, int k) {
        int[] delta = new int[n + 1];
        for (int[] paint : paints) {
            delta[paint[0]]++;                               // one coat starts here
            delta[paint[1] + 1]--;                           // and stops just past here
        }
        int coats = 0, covered = 0;
        for (int i = 0; i < n; i++) {
            coats += delta[i];
            if (coats >= k) covered++;
        }
        return covered;
    }
}
