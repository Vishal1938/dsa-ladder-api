import java.util.*;

class Solution {
    public int minFlipsToSorted(String bits) {
        int zerosRight = 0;
        for (int i = 0; i < bits.length(); i++) if (bits.charAt(i) == '0') zerosRight++;
        int onesLeft = 0, best = zerosRight;                  // the cut before everything: flip every 0
        for (int i = 0; i < bits.length(); i++) {
            if (bits.charAt(i) == '0') zerosRight--;
            else onesLeft++;
            best = Math.min(best, onesLeft + zerosRight);
        }
        return best;
    }
}
