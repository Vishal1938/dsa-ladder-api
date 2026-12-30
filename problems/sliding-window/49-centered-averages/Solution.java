import java.util.*;

class Solution {
    public int[] centeredAverages(int[] nums, int r) {
        int n = nums.length, size = 2 * r + 1;
        int[] out = new int[n];
        Arrays.fill(out, -1);
        if (size > n) return out;
        long sum = 0;
        for (int i = 0; i < n; i++) {
            sum += nums[i];
            if (i >= size) sum -= nums[i - size];
            if (i >= size - 1) out[i - r] = (int) (sum / size);    // the middle of the window just completed
        }
        return out;
    }
}
