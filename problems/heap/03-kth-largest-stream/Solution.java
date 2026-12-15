import java.util.*;

class KthLargest {
    private final int k;
    private final PriorityQueue<Integer> best = new PriorityQueue<>();   // the k largest scores, smallest on top

    public KthLargest(int k, int[] nums) {
        this.k = k;
        for (int score : nums) offer(score);
    }

    public int add(int val) {
        offer(val);
        return best.peek();
    }

    private void offer(int score) {
        best.add(score);
        if (best.size() > k) best.poll();
    }
}
