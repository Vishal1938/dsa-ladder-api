import java.util.*;

class Solution {
    public long countSteady(int[] nums, int limit) {
        Deque<Integer> high = new ArrayDeque<>(), low = new ArrayDeque<>();
        long total = 0;
        int left = 0;
        for (int r = 0; r < nums.length; r++) {
            while (!high.isEmpty() && nums[high.peekLast()] <= nums[r]) high.pollLast();
            high.addLast(r);
            while (!low.isEmpty() && nums[low.peekLast()] >= nums[r]) low.pollLast();
            low.addLast(r);
            while (nums[high.peekFirst()] - (long) nums[low.peekFirst()] > limit) {
                if (high.peekFirst() == left) high.pollFirst();     // the value leaving was the extreme
                if (low.peekFirst() == left) low.pollFirst();
                left++;
            }
            total += r - left + 1;
        }
        return total;
    }
}
