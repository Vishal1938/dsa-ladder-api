import java.util.*;

class Solution {
    public long countEqual01(int[] bits) {
        long count = 0;
        for (int i = 0; i < bits.length; i++) {              // count both kinds in every run again
            int zeros = 0, ones = 0;
            for (int j = i; j < bits.length; j++) {
                if (bits[j] == 0) zeros++;
                else ones++;
                if (zeros == ones) count++;
            }
        }
        return count;
    }
}
