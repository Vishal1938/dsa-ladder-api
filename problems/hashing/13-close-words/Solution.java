import java.util.*;

class Solution {
    public boolean closeWords(String a, String b) {
        if (a.length() != b.length()) return false;
        int[] inA = new int[26], inB = new int[26];
        for (int i = 0; i < a.length(); i++) inA[a.charAt(i) - 'a']++;
        for (int i = 0; i < b.length(); i++) inB[b.charAt(i) - 'a']++;
        for (int c = 0; c < 26; c++)
            if ((inA[c] == 0) != (inB[c] == 0)) return false;    // the same letters have to be present
        Arrays.sort(inA);
        Arrays.sort(inB);
        return Arrays.equals(inA, inB);                          // and the counts have to match as a multiset
    }
}
