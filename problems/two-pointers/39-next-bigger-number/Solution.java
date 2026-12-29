import java.util.*;

class Solution {
    public long nextBigger(long n) {
        char[] d = Long.toString(n).toCharArray();
        int i = d.length - 2;
        while (i >= 0 && d[i] >= d[i + 1]) i--;                   // the last digit with a bigger one to its right
        if (i < 0) return -1;
        int j = d.length - 1;
        while (d[j] <= d[i]) j--;                                 // the smallest digit still above it
        char t = d[i];
        d[i] = d[j];
        d[j] = t;
        for (int from = i + 1, to = d.length - 1; from < to; from++, to--) {   // smallest possible tail
            char c = d[from];
            d[from] = d[to];
            d[to] = c;
        }
        return Long.parseLong(new String(d));
    }
}
