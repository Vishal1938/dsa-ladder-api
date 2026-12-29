import java.util.*;

class Solution {
    public int compareVersions(String a, String b) {
        int i = 0, j = 0;
        while (i < a.length() || j < b.length()) {
            long x = 0, y = 0;                                    // a part that has run out counts as zero
            while (i < a.length() && a.charAt(i) != '.') x = x * 10 + (a.charAt(i++) - '0');
            while (j < b.length() && b.charAt(j) != '.') y = y * 10 + (b.charAt(j++) - '0');
            if (x != y) return x < y ? -1 : 1;
            i++;                                                  // step over the dot, or past the end
            j++;
        }
        return 0;
    }
}
