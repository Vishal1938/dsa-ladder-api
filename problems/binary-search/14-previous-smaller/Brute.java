import java.util.*;

class Solution {
    public int[] prevSmaller(int[] sorted, int[] queries) {
        int[] out = new int[queries.length];
        for (int q = 0; q < queries.length; q++) {
            out[q] = -1;
            for (int i = 0; i < sorted.length; i++)             // walk the whole list for every budget
                if (sorted[i] < queries[q]) out[q] = i;
        }
        return out;
    }
}
