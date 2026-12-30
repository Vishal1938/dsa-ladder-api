import java.util.*;

class Solution {
    public int[] maxPicks(int[] nums, long[] budgets) {
        Arrays.sort(nums);                                       // cheapest first buys the most items
        long[] running = new long[nums.length + 1];
        for (int i = 0; i < nums.length; i++) running[i + 1] = running[i] + nums[i];
        int[] out = new int[budgets.length];
        for (int q = 0; q < budgets.length; q++) {
            int lo = 0, hi = nums.length;
            while (lo < hi) {                                    // the most items whose total still fits
                int mid = lo + (hi - lo + 1) / 2;
                if (running[mid] <= budgets[q]) lo = mid;
                else hi = mid - 1;
            }
            out[q] = lo;
        }
        return out;
    }
}
