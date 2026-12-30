import java.util.*;

class Solution {
    public int[][] firstAndLast(int[] sorted, int[] targets) {
        int[][] out = new int[targets.length][];
        for (int q = 0; q < targets.length; q++) {
            int first = -1, last = -1;
            for (int i = 0; i < sorted.length; i++)
                if (sorted[i] == targets[q]) {
                    if (first < 0) first = i;
                    last = i;
                }
            out[q] = new int[]{first, last};
        }
        return out;
    }
}
