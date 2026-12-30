import java.util.*;

class Solution {
    public long kthPairSum(int[] a, int[] b, long k) {
        long[] all = new long[a.length * b.length];             // build every single total, then sort them
        int at = 0;
        for (int x : a)
            for (int y : b) all[at++] = (long) x + y;
        Arrays.sort(all);
        return all[(int) (k - 1)];
    }
}
