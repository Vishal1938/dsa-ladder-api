import java.util.*;

class Solution {
    public int longestWithinLimit(int[] nums, int limit) {
        int n = nums.length;
        int[] maxQ = new int[n], minQ = new int[n];
        int maxHead = 0, maxTail = 0, minHead = 0, minTail = 0, left = 0, best = 0;
        for (int r = 0; r < n; r++) {
            while (maxTail > maxHead && nums[maxQ[maxTail - 1]] <= nums[r]) maxTail--;
            maxQ[maxTail++] = r;
            while (minTail > minHead && nums[minQ[minTail - 1]] >= nums[r]) minTail--;
            minQ[minTail++] = r;
            while ((long) nums[maxQ[maxHead]] - nums[minQ[minHead]] > limit) {
                if (maxQ[maxHead] == left) maxHead++;
                if (minQ[minHead] == left) minHead++;
                left++;
            }
            best = Math.max(best, r - left + 1);
        }
        return best;
    }
}
