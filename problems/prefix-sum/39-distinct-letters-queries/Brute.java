import java.util.*;

class Solution {
    public int[] distinctInRange(String s, int[][] queries) {
        int[] answer = new int[queries.length];
        for (int j = 0; j < queries.length; j++) {           // walk the whole range again for every question
            boolean[] present = new boolean[26];
            for (int i = queries[j][0]; i <= queries[j][1]; i++) present[s.charAt(i) - 'a'] = true;
            int different = 0;
            for (boolean p : present) if (p) different++;
            answer[j] = different;
        }
        return answer;
    }
}
