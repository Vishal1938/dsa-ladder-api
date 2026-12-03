import java.util.*;

class Solution {
    public int[] insertPositions(int[] sorted, int[] targets) {
        int[] out = new int[targets.length];
        for (int q = 0; q < targets.length; q++) {
            int smaller = 0;
            for (int x : sorted) if (x < targets[q]) smaller++;
            out[q] = smaller;
        }
        return out;
    }
}
