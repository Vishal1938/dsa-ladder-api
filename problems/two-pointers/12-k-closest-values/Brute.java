import java.util.*;

class Solution {
    public int[] kClosest(int[] sorted, int k, int x) {
        Integer[] order = new Integer[sorted.length];                // sort everything by distance and take k
        for (int i = 0; i < sorted.length; i++) order[i] = sorted[i];
        Arrays.sort(order, (p, q) -> {
            long byGap = Math.abs((long) p - x) - Math.abs((long) q - x);
            if (byGap != 0) return byGap < 0 ? -1 : 1;
            return Integer.compare(p, q);
        });
        int[] out = new int[k];
        for (int i = 0; i < k; i++) out[i] = order[i];
        Arrays.sort(out);
        return out;
    }
}
