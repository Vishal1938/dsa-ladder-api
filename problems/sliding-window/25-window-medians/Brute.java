import java.util.*;

class Solution {
    public double[] windowMedians(int[] nums, int k) {
        double[] out = new double[nums.length - k + 1];
        for (int i = 0; i + k <= nums.length; i++) {
            int[] window = Arrays.copyOfRange(nums, i, i + k);
            Arrays.sort(window);
            out[i] = k % 2 == 1 ? window[k / 2]
                    : ((long) window[k / 2 - 1] + window[k / 2]) / 2.0;
        }
        return out;
    }
}
