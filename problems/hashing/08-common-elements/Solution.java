import java.util.*;

class Solution {
    public int[] commonElements(int[] a, int[] b) {
        Map<Integer, Integer> have = new HashMap<>();
        for (int x : a) have.merge(x, 1, Integer::sum);
        List<Integer> both = new ArrayList<>();
        for (int x : b) {
            Integer left = have.get(x);
            if (left != null && left > 0) {
                both.add(x);
                have.put(x, left - 1);                   // that copy is spent and cannot match again
            }
        }
        int[] out = new int[both.size()];
        for (int i = 0; i < out.length; i++) out[i] = both.get(i);
        Arrays.sort(out);
        return out;
    }
}
