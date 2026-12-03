import java.util.*;

class Solution {
    public int kthPairDistance(int[] nums, int k) {
        int[] at = nums.clone();
        Arrays.sort(at);
        int lo = 0, hi = at[at.length - 1] - at[0];
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (pairsWithin(at, mid) >= k) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private long pairsWithin(int[] at, int distance) {
        long pairs = 0;
        int left = 0;
        for (int right = 0; right < at.length; right++) {
            while (at[right] - at[left] > distance) left++;
            pairs += right - left;                  // every partner inside the window
        }
        return pairs;
    }
}
