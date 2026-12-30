import java.util.*;

class Solution {
    public long[] neighbourSums(int[] code, int k) {
        int n = code.length;
        long[] out = new long[n];
        if (k == 0) return out;
        int size = Math.abs(k);
        for (int i = 0; i < n; i++) {                          // add the neighbours up again at every position
            long sum = 0;
            for (int t = 1; t <= size; t++)
                sum += k > 0 ? code[(i + t) % n] : code[((i - t) % n + n) % n];
            out[i] = sum;
        }
        return out;
    }
}
