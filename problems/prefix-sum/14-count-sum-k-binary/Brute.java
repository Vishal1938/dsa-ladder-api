import java.util.*;

class Solution {
    public long countBinarySum(int[] bits, int goal) {
        long count = 0;
        for (int i = 0; i < bits.length; i++) {              // count the on switches of every run again
            int on = 0;
            for (int j = i; j < bits.length; j++) {
                on += bits[j];
                if (on == goal) count++;
            }
        }
        return count;
    }
}
