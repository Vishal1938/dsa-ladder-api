import java.util.*;

class Solution {
    public int compareVersions(String a, String b) {
        String[] left = a.split("\\."), right = b.split("\\.");
        for (int k = 0; k < Math.max(left.length, right.length); k++) {
            long x = k < left.length ? Long.parseLong(left[k]) : 0;
            long y = k < right.length ? Long.parseLong(right[k]) : 0;
            if (x != y) return x < y ? -1 : 1;
        }
        return 0;
    }
}
