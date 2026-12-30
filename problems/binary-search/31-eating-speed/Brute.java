import java.util.*;

class Solution {
    public int minSpeed(int[] piles, int hours) {
        for (int speed = 1; ; speed++) {            // try every speed from the slowest up
            long spent = 0;
            for (int p : piles) spent += (p + speed - 1L) / speed;
            if (spent <= hours) return speed;
        }
    }
}
