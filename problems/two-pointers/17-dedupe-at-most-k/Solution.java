import java.util.*;

class Solution {
    public int[] dedupeAtMostK(int[] sorted, int k) {
        int write = 0;
        for (int read = 0; read < sorted.length; read++)
            // the kept part is sorted too, so the value k back is the kth copy of this value
            if (write < k || sorted[read] != sorted[write - k]) sorted[write++] = sorted[read];
        return Arrays.copyOf(sorted, write);
    }
}
