import java.util.*;

class Solution {
    public int[] countMarked(char[][] grid, int[][] queries) {
        int[] answer = new int[queries.length];
        for (int j = 0; j < queries.length; j++) {           // walk every cell of the block, for every question
            int taken = 0;
            for (int r = queries[j][0]; r <= queries[j][2]; r++)
                for (int c = queries[j][1]; c <= queries[j][3]; c++)
                    if (grid[r][c] == '#') taken++;
            answer[j] = taken;
        }
        return answer;
    }
}
