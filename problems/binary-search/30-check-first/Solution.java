import java.util.*;

class Solution {
    public boolean canFinish(int[] piles, int hours, int speed) {
        long needed = 0;
        for (int pile : piles) {
            needed += pile / speed;
            if (pile % speed != 0) needed++;                    // a part-hour still costs a whole hour
            if (needed > hours) return false;                   // no point adding the rest up
        }
        return needed <= hours;
    }
}
