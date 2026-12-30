import java.util.*;

class Solution {
    public int minSwapsCircular(int[] bits) {
        int n = bits.length, seated = 0;
        for (int b : bits) seated += b;
        if (seated == 0) return 0;
        int inside = 0;
        for (int i = 0; i < seated; i++) inside += bits[i];
        int best = inside;
        for (int start = 1; start < n; start++) {            // slide the window once round the table
            inside -= bits[start - 1];
            inside += bits[(start + seated - 1) % n];
            best = Math.max(best, inside);
        }
        return seated - best;                                 // the empty seats left inside the best block
    }
}
