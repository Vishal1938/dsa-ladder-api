import java.util.*;

class Solution {
    public int countWindowsAtLeast(int[] nums, int k, int threshold) {
        long need = (long) threshold * k;           // compare totals, never averages
        long sum = 0;
        for (int i = 0; i < k; i++) sum += nums[i];
        int good = sum >= need ? 1 : 0;
        for (int r = k; r < nums.length; r++) {
            sum += nums[r] - nums[r - k];
            if (sum >= need) good++;
        }
        return good;
    }
}
