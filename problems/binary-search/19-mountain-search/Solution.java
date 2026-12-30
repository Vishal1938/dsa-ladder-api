import java.util.*;

class Solution {
    public int searchMountain(int[] mountain, int target) {
        int lo = 0, hi = mountain.length - 1;
        while (lo < hi) {                                       // the summit: where the rise stops
            int mid = lo + (hi - lo) / 2;
            if (mountain[mid] < mountain[mid + 1]) lo = mid + 1;
            else hi = mid;
        }
        int peak = lo;
        int up = search(mountain, 0, peak, target, true);        // the earliest answer is on the way up
        if (up >= 0) return up;
        return search(mountain, peak + 1, mountain.length - 1, target, false);
    }

    private int search(int[] a, int lo, int hi, int target, boolean rising) {
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            if (a[mid] == target) return mid;
            boolean goRight = rising ? a[mid] < target : a[mid] > target;
            if (goRight) lo = mid + 1;
            else hi = mid - 1;
        }
        return -1;
    }
}
