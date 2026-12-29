import java.util.*;

class Solution {
    public int[] sortedUnion(int[] a, int[] b) {
        TreeSet<Integer> all = new TreeSet<>();                  // throw everything into a sorted set
        for (int x : a) all.add(x);
        for (int x : b) all.add(x);
        int[] out = new int[all.size()];
        int at = 0;
        for (int x : all) out[at++] = x;
        return out;
    }
}
