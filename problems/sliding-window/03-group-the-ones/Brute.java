import java.util.*;

class Solution {
    public int minSwapsCircular(int[] bits) {
        int n = bits.length, seated = 0;
        for (int b : bits) seated += b;
        if (seated == 0) return 0;
        int best = 0;
        for (int start = 0; start < n; start++) {             // count the block again at every seat
            int inside = 0;
            for (int t = 0; t < seated; t++) inside += bits[(start + t) % n];
            best = Math.max(best, inside);
        }
        return seated - best;
    }
}
