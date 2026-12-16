import java.util.*;

class Solution {
    public int coveredAtLeastK(int n, int[][] paints, int k) {
        int[] coats = new int[n];
        for (int[] paint : paints)                           // coat every plank of every range, one at a time
            for (int i = paint[0]; i <= paint[1]; i++) coats[i]++;
        int covered = 0;
        for (int c : coats) if (c >= k) covered++;
        return covered;
    }
}
