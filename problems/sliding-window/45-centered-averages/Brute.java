import java.util.*;

class Solution {
    public int[] centeredAverages(int[] nums, int r) {
        int n = nums.length;
        int[] out = new int[n];
        for (int i = 0; i < n; i++) {                              // add the whole range up again each time
            if (i - r < 0 || i + r >= n) {
                out[i] = -1;
                continue;
            }
            long sum = 0;
            for (int j = i - r; j <= i + r; j++) sum += nums[j];
            out[i] = (int) (sum / (2L * r + 1));
        }
        return out;
    }
}
