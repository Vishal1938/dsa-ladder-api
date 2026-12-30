import java.util.*;

class Solution {
    public int kthOfTwo(int[] a, int[] b, int k) {
        int[] merged = new int[a.length + b.length];            // merge the pair outright and index into it
        int i = 0, j = 0, at = 0;
        while (i < a.length || j < b.length) {
            if (j == b.length || (i < a.length && a[i] <= b[j])) merged[at++] = a[i++];
            else merged[at++] = b[j++];
        }
        return merged[k - 1];
    }
}
