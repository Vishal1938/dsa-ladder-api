import java.util.*;

class Solution {
    public long minJoinCost(int[] ropes) {
        PriorityQueue<Long> heap = new PriorityQueue<>();
        for (int length : ropes) heap.add((long) length);
        long total = 0;
        while (heap.size() > 1) {
            long joined = heap.poll() + heap.poll();
            total += joined;
            heap.add(joined);                                    // the new piece can be joined again
        }
        return total;
    }
}
