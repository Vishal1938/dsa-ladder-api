import java.util.*;

class Solution {
    public double medianTwoSorted(int[] a, int[] b) {
        int[] all = new int[a.length + b.length];
        int at = 0;
        for (int x : a) all[at++] = x;
        for (int x : b) all[at++] = x;
        Arrays.sort(all);
        int n = all.length;
        return n % 2 == 1 ? all[n / 2] : ((long) all[n / 2 - 1] + all[n / 2]) / 2.0;
    }
}
