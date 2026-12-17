import java.util.*;

class Solution {
    public boolean[] canRearrange(String s, int[][] queries) {
        int[] mask = new int[s.length() + 1];                // bit per letter: 1 when its count so far is odd
        for (int i = 0; i < s.length(); i++) mask[i + 1] = mask[i] ^ (1 << (s.charAt(i) - 'a'));
        boolean[] answer = new boolean[queries.length];
        for (int j = 0; j < queries.length; j++) {
            int odd = mask[queries[j][1] + 1] ^ mask[queries[j][0]];
            answer[j] = Integer.bitCount(odd) <= 1;          // at most one letter may sit in the middle
        }
        return answer;
    }
}
