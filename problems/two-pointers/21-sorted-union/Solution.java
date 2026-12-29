import java.util.*;

class Solution {
    public int[] sortedUnion(int[] a, int[] b) {
        int[] out = new int[a.length + b.length];
        int i = 0, j = 0, write = 0;
        while (i < a.length || j < b.length) {
            int next;
            if (j == b.length || (i < a.length && a[i] <= b[j])) next = a[i++];
            else next = b[j++];
            if (write == 0 || out[write - 1] != next) out[write++] = next;   // skip what was just written
        }
        return Arrays.copyOf(out, write);
    }
}
