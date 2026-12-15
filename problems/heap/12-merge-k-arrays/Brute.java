import java.util.*;

class Solution {
    public int[] mergeKArrays(int[][] arrays) {
        int[] merged = new int[0];
        for (int[] list : arrays) merged = merge(merged, list);  // walks everything merged so far, every time
        return merged;
    }

    private int[] merge(int[] a, int[] b) {
        int[] out = new int[a.length + b.length];
        int i = 0, j = 0, at = 0;
        while (i < a.length && j < b.length) out[at++] = a[i] <= b[j] ? a[i++] : b[j++];
        while (i < a.length) out[at++] = a[i++];
        while (j < b.length) out[at++] = b[j++];
        return out;
    }
}
