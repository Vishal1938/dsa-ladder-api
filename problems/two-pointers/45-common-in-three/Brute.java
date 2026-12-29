import java.util.*;

class Solution {
    public int[] commonInThree(int[] a, int[] b, int[] c) {
        Set<Integer> inA = new TreeSet<>();                       // three sets and an intersection
        for (int x : a) inA.add(x);
        Set<Integer> inB = new HashSet<>();
        for (int x : b) inB.add(x);
        Set<Integer> inC = new HashSet<>();
        for (int x : c) inC.add(x);
        inA.retainAll(inB);
        inA.retainAll(inC);
        int[] out = new int[inA.size()];
        int at = 0;
        for (int x : inA) out[at++] = x;
        return out;
    }
}
