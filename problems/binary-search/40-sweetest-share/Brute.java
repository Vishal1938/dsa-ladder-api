import java.util.*;

class Solution {
    public int maxMinPiece(int[] sweetness, int cuts) {
        int total = 0;
        for (int s : sweetness) total += s;
        for (int want = total / (cuts + 1); want >= 0; want--) {   // try every share from the best down
            int made = 0, running = 0;
            for (int s : sweetness) {
                running += s;
                if (running >= want) {
                    made++;
                    running = 0;
                }
            }
            if (made >= cuts + 1) return want;
        }
        return 0;
    }
}
