import java.util.*;

class MedianFinder {
    private final PriorityQueue<Integer> lower = new PriorityQueue<>(Comparator.reverseOrder());
    private final PriorityQueue<Integer> upper = new PriorityQueue<>();

    public MedianFinder() { }

    public void addNum(int num) {
        lower.add(num);
        upper.add(lower.poll());                                 // the new biggest of the lower half moves across
        if (upper.size() > lower.size()) lower.add(upper.poll());
    }

    public double findMedian() {
        if (lower.size() > upper.size()) return lower.peek();
        return (lower.peek() + (double) upper.peek()) / 2;
    }
}
