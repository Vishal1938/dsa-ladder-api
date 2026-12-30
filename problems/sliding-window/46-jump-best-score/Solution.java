import java.util.*;

class Solution {
    public long bestJumpScore(int[] nums, int k) {
        int n = nums.length;
        long[] best = new long[n];
        Deque<Integer> window = new ArrayDeque<>();            // indexes, their best scores decreasing
        best[0] = nums[0];
        window.addLast(0);
        for (int i = 1; i < n; i++) {
            while (window.peekFirst() < i - k) window.pollFirst();
            best[i] = nums[i] + best[window.peekFirst()];      // the best square you could have jumped from
            while (!window.isEmpty() && best[window.peekLast()] <= best[i]) window.pollLast();
            window.addLast(i);
        }
        return best[n - 1];
    }
}
