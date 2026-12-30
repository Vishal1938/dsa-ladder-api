import java.util.*;

class Solution {
    public int[] countOccurrences(int[] sorted, int[] targets) {
        int[] out = new int[targets.length];
        for (int q = 0; q < targets.length; q++)
            for (int x : sorted)                               // count the whole catalogue for every title
                if (x == targets[q]) out[q]++;
        return out;
    }
}
