import java.util.*;

class Solution {
    public int[] strongPairs(int[] spells, int[] potions, long target) {
        int[] out = new int[spells.length];
        for (int s = 0; s < spells.length; s++)
            for (int p : potions)                               // try every potion against every spell
                if ((long) spells[s] * p >= target) out[s]++;
        return out;
    }
}
