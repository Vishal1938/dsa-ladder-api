import java.util.*;

class KthLargest {
    private final int k;
    private final List<Integer> scores = new ArrayList<>();             // everything, re-sorted on every call

    public KthLargest(int k, int[] nums) {
        this.k = k;
        for (int score : nums) scores.add(score);
    }

    public int add(int val) {
        scores.add(val);
        List<Integer> sorted = new ArrayList<>(scores);
        Collections.sort(sorted);
        return sorted.get(sorted.size() - k);
    }
}
