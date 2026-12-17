import java.util.*;

class Solution {
    public int[] distinctInRange(String s, int[][] queries) {
        int[][] seen = new int[26][s.length() + 1];          // how many of each letter in the first i positions
        for (int i = 0; i < s.length(); i++) {
            for (int letter = 0; letter < 26; letter++) seen[letter][i + 1] = seen[letter][i];
            seen[s.charAt(i) - 'a'][i + 1]++;
        }
        int[] answer = new int[queries.length];
        for (int j = 0; j < queries.length; j++) {
            int l = queries[j][0], r = queries[j][1], different = 0;
            for (int letter = 0; letter < 26; letter++)
                if (seen[letter][r + 1] > seen[letter][l]) different++;
            answer[j] = different;
        }
        return answer;
    }
}
