import java.util.*;

class Solution {
    public String removeKDuplicates(String s, int k) {
        char[] letter = new char[s.length()];
        int[] run = new int[s.length()];
        int levels = 0;
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (levels > 0 && letter[levels - 1] == c) {
                if (++run[levels - 1] == k) levels--;
            } else {
                letter[levels] = c;
                run[levels++] = 1;
            }
        }
        StringBuilder out = new StringBuilder();
        for (int i = 0; i < levels; i++)
            for (int t = 0; t < run[i]; t++) out.append(letter[i]);
        return out.toString();
    }
}
