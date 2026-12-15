import java.util.*;

class Solution {
    public double minHireCost(int[] quality, int[] wage, int k) {
        Integer[] byRate = new Integer[quality.length];
        for (int i = 0; i < byRate.length; i++) byRate[i] = i;
        // wage[p] / quality[p] <= wage[q] / quality[q], compared without dividing
        Arrays.sort(byRate, (p, q) -> Long.compare((long) wage[p] * quality[q], (long) wage[q] * quality[p]));
        PriorityQueue<Integer> team = new PriorityQueue<>(Comparator.reverseOrder());
        long work = 0;
        double best = Double.MAX_VALUE;
        for (int i : byRate) {
            team.add(quality[i]);
            work += quality[i];
            if (team.size() > k) work -= team.poll();            // drop the biggest workload
            if (team.size() == k) best = Math.min(best, (double) work * wage[i] / quality[i]);
        }
        return best;
    }
}
