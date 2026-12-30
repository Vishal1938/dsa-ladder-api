import java.util.*;

class Solution {
    public double[] windowMedians(int[] nums, int k) {
        // low holds the smaller half (its largest value on top), high the larger half
        TreeMap<Integer, Integer> low = new TreeMap<>(), high = new TreeMap<>();
        int lowSize = 0, highSize = 0;
        double[] out = new double[nums.length - k + 1];
        for (int r = 0; r < nums.length; r++) {
            if (lowSize == 0 || nums[r] <= low.lastKey()) { low.merge(nums[r], 1, Integer::sum); lowSize++; }
            else { high.merge(nums[r], 1, Integer::sum); highSize++; }
            if (r >= k) {
                int gone = nums[r - k];
                if (!low.isEmpty() && gone <= low.lastKey()) {
                    if (low.merge(gone, -1, Integer::sum) == 0) low.remove(gone);
                    lowSize--;
                } else {
                    if (high.merge(gone, -1, Integer::sum) == 0) high.remove(gone);
                    highSize--;
                }
            }
            while (lowSize > highSize + 1) {
                int top = low.lastKey();
                if (low.merge(top, -1, Integer::sum) == 0) low.remove(top);
                lowSize--;
                high.merge(top, 1, Integer::sum);
                highSize++;
            }
            while (highSize > lowSize) {
                int bottom = high.firstKey();
                if (high.merge(bottom, -1, Integer::sum) == 0) high.remove(bottom);
                highSize--;
                low.merge(bottom, 1, Integer::sum);
                lowSize++;
            }
            if (r >= k - 1)
                out[r - k + 1] = k % 2 == 1 ? low.lastKey()
                        : ((long) low.lastKey() + high.firstKey()) / 2.0;
        }
        return out;
    }
}
