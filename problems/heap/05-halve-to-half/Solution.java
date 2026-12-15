import java.util.*;

class Solution {
    public int minHalvings(int[] nums) {
        PriorityQueue<Double> heap = new PriorityQueue<>(Comparator.reverseOrder());
        double total = 0;
        for (int load : nums) {
            heap.add((double) load);
            total += load;
        }
        double target = total / 2;
        int moves = 0;
        while (total > target) {
            double half = heap.poll() / 2;                       // halving is exact in binary floating point
            total -= half;
            heap.add(half);
            moves++;
        }
        return moves;
    }
}
