import java.util.*;

class Solution {
    public int kthLargest(int[] nums, int k) {
        PriorityQueue<Integer> best = new PriorityQueue<>();     // the k largest so far, smallest on top
        for (int value : nums) {
            best.add(value);
            if (best.size() > k) best.poll();                    // the smallest of k + 1 cannot be the answer
        }
        return best.peek();
    }
}
