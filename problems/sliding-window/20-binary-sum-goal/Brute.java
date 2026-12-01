import java.util.*;

class Solution {
    public long countSumExactly(int[] bits, int goal) {
        long count = 0;
        for (int i = 0; i < bits.length; i++) {
            int sum = 0;
            for (int j = i; j < bits.length; j++) {
                sum += bits[j];
                if (sum == goal) count++;
            }
        }
        return count;
    }
}
