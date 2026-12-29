import java.util.*;

class Solution {
    public int[] commonInThree(int[] a, int[] b, int[] c) {
        List<Integer> all = new ArrayList<>();
        int i = 0, j = 0, k = 0;
        while (i < a.length && j < b.length && k < c.length) {
            int top = Math.max(a[i], Math.max(b[j], c[k]));
            if (a[i] == top && b[j] == top && c[k] == top) {
                if (all.isEmpty() || all.get(all.size() - 1) != top) all.add(top);   // once each
                i++;
                j++;
                k++;
            } else {                                              // everything behind the leader moves up
                if (a[i] < top) i++;
                if (b[j] < top) j++;
                if (c[k] < top) k++;
            }
        }
        int[] out = new int[all.size()];
        for (int t = 0; t < out.length; t++) out[t] = all.get(t);
        return out;
    }
}
