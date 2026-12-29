import java.util.*;

class Solution {
    public boolean closeWords(String a, String b) {
        if (a.length() != b.length()) return false;
        int[] inA = new int[26], inB = new int[26];
        for (int c = 0; c < 26; c++) {                           // one whole pass per letter of the alphabet
            char letter = (char) ('a' + c);
            for (int i = 0; i < a.length(); i++) if (a.charAt(i) == letter) inA[c]++;
            for (int i = 0; i < b.length(); i++) if (b.charAt(i) == letter) inB[c]++;
        }
        for (int c = 0; c < 26; c++) if ((inA[c] == 0) != (inB[c] == 0)) return false;
        for (int i = 0; i < 26; i++)                             // selection sort, both tallies at once
            for (int j = i + 1; j < 26; j++) {
                if (inA[j] < inA[i]) { int t = inA[i]; inA[i] = inA[j]; inA[j] = t; }
                if (inB[j] < inB[i]) { int t = inB[i]; inB[i] = inB[j]; inB[j] = t; }
            }
        for (int c = 0; c < 26; c++) if (inA[c] != inB[c]) return false;
        return true;
    }
}
