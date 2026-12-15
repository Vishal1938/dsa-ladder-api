import java.util.*;

class Solution {
    public long maxScore(int[] a, int[] b, int k) {
        Integer[] byReliability = new Integer[a.length];
        for (int i = 0; i < byReliability.length; i++) byReliability[i] = i;
        Arrays.sort(byReliability, (p, q) -> Integer.compare(b[q], b[p]));   // most reliable first
        PriorityQueue<Integer> chosen = new PriorityQueue<>();               // the k largest outputs so far
        long sum = 0, best = 0;
        for (int i : byReliability) {
            chosen.add(a[i]);
            sum += a[i];
            if (chosen.size() > k) sum -= chosen.poll();
            if (chosen.size() == k) best = Math.max(best, sum * b[i]);       // b[i] is the smallest in hand
        }
        return best;
    }
}
