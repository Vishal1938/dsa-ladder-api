import java.util.*;

class Solution {
    public boolean[] canRearrange(String s, int[][] queries) {
        boolean[] answer = new boolean[queries.length];
        for (int j = 0; j < queries.length; j++) {           // count the letters of the range again, every time
            int[] count = new int[26];
            for (int i = queries[j][0]; i <= queries[j][1]; i++) count[s.charAt(i) - 'a']++;
            int odd = 0;
            for (int c : count) if (c % 2 == 1) odd++;
            answer[j] = odd <= 1;
        }
        return answer;
    }
}
