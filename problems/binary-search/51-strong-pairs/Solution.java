import java.util.*;

class Solution {
    public int[] strongPairs(int[] spells, int[] potions, long target) {
        Arrays.sort(potions);
        int m = potions.length;
        int[] out = new int[spells.length];
        for (int s = 0; s < spells.length; s++) {
            // the weakest potion that still reaches the target, rounding UP so it really does reach it
            long need = (target + spells[s] - 1) / spells[s];
            int lo = 0, hi = m;
            while (lo < hi) {
                int mid = lo + (hi - lo) / 2;
                if (potions[mid] >= need) hi = mid;
                else lo = mid + 1;
            }
            out[s] = m - lo;
        }
        return out;
    }
}
