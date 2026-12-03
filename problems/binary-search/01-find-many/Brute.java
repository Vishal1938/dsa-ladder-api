import java.util.*;

class Solution {
    public int[] findAll(int[] sorted, int[] targets) {
        int[] out = new int[targets.length];
        for (int q = 0; q < targets.length; q++) {
            out[q] = -1;
            for (int i = 0; i < sorted.length; i++)
                if (sorted[i] == targets[q]) { out[q] = i; break; }
        }
        return out;
    }
}
