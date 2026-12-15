import java.util.*;

class Solution {
    public int lastStone(int[] stones) {
        TreeMap<Integer, Integer> yard = new TreeMap<>();        // a counted set, read from the top each time
        for (int weight : stones) yard.merge(weight, 1, Integer::sum);
        int left = stones.length;
        while (left > 1) {
            int heaviest = take(yard);
            int next = take(yard);
            left -= 2;
            if (heaviest != next) {
                yard.merge(heaviest - next, 1, Integer::sum);
                left++;
            }
        }
        return left == 0 ? 0 : yard.lastKey();
    }

    /** Removes and returns the largest weight in the yard. */
    private int take(TreeMap<Integer, Integer> yard) {
        int weight = yard.lastKey();
        if (yard.merge(weight, -1, Integer::sum) == 0) yard.remove(weight);
        return weight;
    }
}
