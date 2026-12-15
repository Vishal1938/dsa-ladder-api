import java.util.*;

class MedianFinder {
    private final List<Integer> seen = new ArrayList<>();

    public MedianFinder() { }

    public void addNum(int num) {
        seen.add(num);
    }

    public double findMedian() {
        List<Integer> sorted = new ArrayList<>(seen);            // sort the whole history, every single question
        Collections.sort(sorted);
        int n = sorted.size();
        if (n % 2 == 1) return sorted.get(n / 2);
        return (sorted.get(n / 2 - 1) + (double) sorted.get(n / 2)) / 2;
    }
}
