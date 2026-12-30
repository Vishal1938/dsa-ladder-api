import java.util.*;

class Solution {
    public long[] neighbourSums(int[] code, int k) {
        int n = code.length;
        long[] out = new long[n];
        if (k == 0) return out;
        int size = Math.abs(k);
        // for a positive k the window for position 0 is 1..size; for a negative one it is n-size..n-1
        int start = k > 0 ? 1 : n - size;
        long window = 0;
        for (int t = 0; t < size; t++) window += code[(start + t) % n];
        out[0] = window;
        for (int i = 1; i < n; i++) {
            window -= code[(start + i - 1) % n];
            window += code[(start + i + size - 1) % n];
            out[i] = window;
        }
        return out;
    }
}
