import java.util.*;

class Solution {
    public int[] findAllDesc(int[] desc, int[] targets) {
        int[] out = new int[targets.length];
        for (int q = 0; q < targets.length; q++) {
            out[q] = -1;
            for (int i = 0; i < desc.length; i++)              // walk the whole board for every lookup
                if (desc[i] == targets[q]) {
                    out[q] = i;
                    break;
                }
        }
        return out;
    }
}
