import java.util.*;

class Solution {
    public int maxMinPiece(int[] sweetness, int cuts) {
        int lo = Integer.MAX_VALUE, total = 0;
        for (int s : sweetness) {
            lo = Math.min(lo, s);
            total += s;
        }
        int hi = total / (cuts + 1);                            // no piece can beat the fair share
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;                   // round up, or lo = mid would not move
            if (pieces(sweetness, mid) >= cuts + 1) lo = mid;
            else hi = mid - 1;
        }
        return lo;
    }

    private int pieces(int[] sweetness, int want) {
        int made = 0, running = 0;
        for (int s : sweetness) {
            running += s;
            if (running >= want) {                              // cut here and start the next piece
                made++;
                running = 0;
            }
        }
        return made;
    }
}
