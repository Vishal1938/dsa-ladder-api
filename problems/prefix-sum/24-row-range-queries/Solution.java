import java.util.*;

class Solution {
    public long[] rowSegmentSums(int[][] grid, int[][] queries) {
        long[][] prefix = new long[grid.length][];
        for (int r = 0; r < grid.length; r++) {              // one prefix array per row, built once
            prefix[r] = new long[grid[r].length + 1];
            for (int c = 0; c < grid[r].length; c++) prefix[r][c + 1] = prefix[r][c] + grid[r][c];
        }
        long[] answer = new long[queries.length];
        for (int j = 0; j < queries.length; j++)
            answer[j] = prefix[queries[j][0]][queries[j][2] + 1] - prefix[queries[j][0]][queries[j][1]];
        return answer;
    }
}
