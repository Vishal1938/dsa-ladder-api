import java.util.*;

class Solution {
    public long countOddSums(int[] nums) {
        long[] byParity = {1, 0};                            // the empty prefix totals 0, which is even
        int parity = 0;
        for (int value : nums) {
            parity ^= value & 1;
            byParity[parity]++;
        }
        return byParity[0] * byParity[1];                    // every even prefix pairs with every odd one
    }
}
