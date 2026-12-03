import java.util.*;

class Solution {
    public int minSpeed(int[] piles, int hours) {
        int lo = 1, hi = 1;
        for (int p : piles) hi = Math.max(hi, p);
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (canFinish(piles, mid, hours)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private boolean canFinish(int[] piles, int speed, int hours) {
        long spent = 0;
        for (int p : piles) {
            spent += (p + speed - 1L) / speed;      // round the hours for this pile up
            if (spent > hours) return false;
        }
        return true;
    }
}
