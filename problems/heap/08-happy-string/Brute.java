import java.util.*;

class Solution {
    public String longestHappy(int a, int b, int c) {
        int[] left = {a, b, c};
        StringBuilder out = new StringBuilder();
        while (true) {
            int pick = -1;                                       // check all three kinds at every position
            for (int kind = 0; kind < 3; kind++) {
                if (left[kind] == 0) continue;
                int len = out.length();
                if (len >= 2 && out.charAt(len - 1) == (char) ('a' + kind)
                             && out.charAt(len - 2) == (char) ('a' + kind)) continue;
                if (pick < 0 || left[kind] > left[pick]) pick = kind;
            }
            if (pick < 0) return out.toString();
            out.append((char) ('a' + pick));
            left[pick]--;
        }
    }
}
