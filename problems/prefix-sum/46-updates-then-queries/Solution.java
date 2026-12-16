import java.util.*;

class Solution {
    public long[] updatesThenQueries(int n, int[][] updates, int[][] queries) {
        long[] delta = new long[n + 1];
        for (int[] u : updates) {
            delta[u[0]] += u[2];
            delta[u[1] + 1] -= u[2];
        }
        long[] prefix = new long[n + 1];                     // settle the lines, then total them, in one sweep
        long value = 0;
        for (int i = 0; i < n; i++) {
            value += delta[i];
            prefix[i + 1] = prefix[i] + value;
        }
        long[] answer = new long[queries.length];
        for (int j = 0; j < queries.length; j++)
            answer[j] = prefix[queries[j][1] + 1] - prefix[queries[j][0]];
        return answer;
    }
}
