import java.util.*;

class Solution {
    public int lastStone(int[] stones) {
        PriorityQueue<Integer> heap = new PriorityQueue<>(Comparator.reverseOrder());
        for (int weight : stones) heap.add(weight);
        while (heap.size() > 1) {
            int heaviest = heap.poll(), next = heap.poll();
            if (heaviest != next) heap.add(heaviest - next);
        }
        return heap.isEmpty() ? 0 : heap.poll();
    }
}
