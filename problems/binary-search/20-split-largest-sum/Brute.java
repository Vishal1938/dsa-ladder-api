import java.util.*;

class Solution {
    public int splitMinLargest(int[] nums, int k) {
        int start = 0;
        for (int x : nums) start = Math.max(start, x);
        for (int limit = start; ; limit++) {        // raise the allowance one at a time
            int parts = 1;
            long load = 0;
            for (int x : nums) {
                if (load + x > limit) { parts++; load = 0; }
                load += x;
            }
            if (parts <= k) return limit;
        }
    }
}
