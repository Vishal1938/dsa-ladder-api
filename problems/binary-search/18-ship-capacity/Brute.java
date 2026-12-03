import java.util.*;

class Solution {
    public int minCapacity(int[] weights, int days) {
        int start = 0;
        for (int w : weights) start = Math.max(start, w);
        for (int capacity = start; ; capacity++) {  // try every capacity upwards
            int used = 1;
            long load = 0;
            for (int w : weights) {
                if (load + w > capacity) { used++; load = 0; }
                load += w;
            }
            if (used <= days) return capacity;
        }
    }
}
