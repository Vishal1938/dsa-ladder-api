import java.util.*;

class Solution {
    public int[] commonElements(int[] a, int[] b) {
        boolean[] used = new boolean[a.length];
        List<Integer> both = new ArrayList<>();
        for (int x : b)                                  // hunt through the whole first list for every part
            for (int i = 0; i < a.length; i++)
                if (!used[i] && a[i] == x) {
                    used[i] = true;
                    both.add(x);
                    break;
                }
        int[] out = new int[both.size()];
        for (int i = 0; i < out.length; i++) out[i] = both.get(i);
        Arrays.sort(out);
        return out;
    }
}
