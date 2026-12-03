import java.util.*;

class Solution {
    public int smallestDivisor(int[] nums, int threshold) {
        for (int divisor = 1; ; divisor++) {
            long total = 0;
            for (int x : nums) total += (x + divisor - 1L) / divisor;
            if (total <= threshold) return divisor;
        }
    }
}
