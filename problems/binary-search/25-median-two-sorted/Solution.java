import java.util.*;

class Solution {
    public double medianTwoSorted(int[] a, int[] b) {
        if (a.length > b.length) return medianTwoSorted(b, a);
        int n = a.length, m = b.length, half = (n + m + 1) / 2;
        int lo = 0, hi = n;
        while (lo < hi) {                           // smallest cut in a that is large enough
            int cut = lo + (hi - lo) / 2;
            if (a[cut] < b[half - cut - 1]) lo = cut + 1;
            else hi = cut;
        }
        int cutA = lo, cutB = half - cutA;
        long leftMax = Long.MIN_VALUE;
        if (cutA > 0) leftMax = Math.max(leftMax, a[cutA - 1]);
        if (cutB > 0) leftMax = Math.max(leftMax, b[cutB - 1]);
        if ((n + m) % 2 == 1) return leftMax;
        long rightMin = Long.MAX_VALUE;
        if (cutA < n) rightMin = Math.min(rightMin, a[cutA]);
        if (cutB < m) rightMin = Math.min(rightMin, b[cutB]);
        return (leftMax + rightMin) / 2.0;
    }
}
