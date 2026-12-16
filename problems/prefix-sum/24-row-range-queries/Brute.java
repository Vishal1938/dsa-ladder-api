import java.util.*;

class Solution {
    public long[] rowSegmentSums(int[][] grid, int[][] queries) {
        long[] answer = new long[queries.length];
        for (int j = 0; j < queries.length; j++) {           // walk the segment again for every question
            long sum = 0;
            for (int c = queries[j][1]; c <= queries[j][2]; c++) sum += grid[queries[j][0]][c];
            answer[j] = sum;
        }
        return answer;
    }
}
