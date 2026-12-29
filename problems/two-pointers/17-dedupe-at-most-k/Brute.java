import java.util.*;

class Solution {
    public int[] dedupeAtMostK(int[] sorted, int k) {
        List<Integer> kept = new ArrayList<>();
        int i = 0;
        while (i < sorted.length) {                                 // count each run, then keep min(run, k)
            int j = i;
            while (j < sorted.length && sorted[j] == sorted[i]) j++;
            for (int t = 0; t < Math.min(j - i, k); t++) kept.add(sorted[i]);
            i = j;
        }
        int[] out = new int[kept.size()];
        for (int t = 0; t < out.length; t++) out[t] = kept.get(t);
        return out;
    }
}
