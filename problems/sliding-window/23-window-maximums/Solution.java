import java.util.*;

class Solution {
    public int[] windowMax(int[] nums, int k) {
        int n = nums.length;
        int[] best = new int[n - k + 1];
        int[] queue = new int[n];                   // indexes, their values decreasing
        int head = 0, tail = 0;
        for (int r = 0; r < n; r++) {
            while (tail > head && nums[queue[tail - 1]] <= nums[r]) tail--;
            queue[tail++] = r;
            if (queue[head] <= r - k) head++;       // the front has slid out of the window
            if (r >= k - 1) best[r - k + 1] = nums[queue[head]];
        }
        return best;
    }
}
