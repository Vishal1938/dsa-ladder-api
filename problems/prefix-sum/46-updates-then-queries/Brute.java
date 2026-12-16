import java.util.*;

class Solution {
    public long[] updatesThenQueries(int n, int[][] updates, int[][] queries) {
        long[] line = new long[n];
        for (int[] u : updates)                              // apply each instruction line by line
            for (int i = u[0]; i <= u[1]; i++) line[i] += u[2];
        long[] answer = new long[queries.length];
        for (int j = 0; j < queries.length; j++) {           // then add each range up again
            long sum = 0;
            for (int i = queries[j][0]; i <= queries[j][1]; i++) sum += line[i];
            answer[j] = sum;
        }
        return answer;
    }
}
