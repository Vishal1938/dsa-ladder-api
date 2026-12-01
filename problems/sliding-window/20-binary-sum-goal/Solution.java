import java.util.*;

class Solution {
    public long countSumExactly(int[] bits, int goal) {
        return atMost(bits, goal) - atMost(bits, goal - 1);
    }

    /** Stretches whose total is at most goal; this one does shrink cleanly. */
    private long atMost(int[] bits, int goal) {
        if (goal < 0) return 0;
        long count = 0;
        int left = 0, sum = 0;
        for (int r = 0; r < bits.length; r++) {
            sum += bits[r];
            while (sum > goal) sum -= bits[left++];
            count += r - left + 1;
        }
        return count;
    }
}
