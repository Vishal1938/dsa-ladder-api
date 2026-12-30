import java.util.*;

class Solution {
    public boolean canFinish(int[] piles, int hours, int speed) {
        long needed = 0;
        for (int pile : piles) needed += ((long) pile + speed - 1) / speed;   // the other rounding-up trick
        return needed <= hours;
    }
}
