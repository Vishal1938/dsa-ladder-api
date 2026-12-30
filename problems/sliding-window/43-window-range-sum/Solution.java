import java.util.*;

class Solution {
    public long sumOfWindowRanges(int[] nums, int k) {
        Deque<Integer> high = new ArrayDeque<>(), low = new ArrayDeque<>();
        long total = 0;
        for (int r = 0; r < nums.length; r++) {
            while (!high.isEmpty() && nums[high.peekLast()] <= nums[r]) high.pollLast();
            high.addLast(r);
            while (!low.isEmpty() && nums[low.peekLast()] >= nums[r]) low.pollLast();
            low.addLast(r);
            while (high.peekFirst() <= r - k) high.pollFirst();      // drop what has left the window
            while (low.peekFirst() <= r - k) low.pollFirst();
            if (r >= k - 1) total += (long) nums[high.peekFirst()] - nums[low.peekFirst()];
        }
        return total;
    }
}
