import java.util.*;

class Solution {
    public long nextBigger(long n) {
        char[] d = Long.toString(n).toCharArray();
        for (int i = d.length - 2; i >= 0; i--) {                 // rightmost place that can be raised
            int pick = -1;
            for (int j = i + 1; j < d.length; j++)
                if (d[j] > d[i] && (pick < 0 || d[j] <= d[pick])) pick = j;
            if (pick < 0) continue;
            char t = d[i];
            d[i] = d[pick];
            d[pick] = t;
            char[] tail = Arrays.copyOfRange(d, i + 1, d.length);
            Arrays.sort(tail);                                    // sorting the tail makes it the smallest
            System.arraycopy(tail, 0, d, i + 1, tail.length);
            return Long.parseLong(new String(d));
        }
        return -1;
    }
}
