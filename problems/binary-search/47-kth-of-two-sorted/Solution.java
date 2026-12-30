import java.util.*;

class Solution {
    public int kthOfTwo(int[] a, int[] b, int k) {
        int i = 0, j = 0;
        while (true) {
            if (i == a.length) return b[j + k - 1];             // one list is spent, so count on in the other
            if (j == b.length) return a[i + k - 1];
            if (k == 1) return Math.min(a[i], b[j]);
            int step = k / 2;
            int endA = Math.min(i + step, a.length) - 1;        // the step-th entry left in each list
            int endB = Math.min(j + step, b.length) - 1;
            if (a[endA] <= b[endB]) {                           // that whole block of a is too small to be the answer
                k -= endA - i + 1;
                i = endA + 1;
            } else {
                k -= endB - j + 1;
                j = endB + 1;
            }
        }
    }
}
