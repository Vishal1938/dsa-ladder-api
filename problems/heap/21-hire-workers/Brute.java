import java.util.*;

class Solution {
    public double minHireCost(int[] quality, int[] wage, int k) {
        double best = Double.MAX_VALUE;
        for (int i = 0; i < quality.length; i++) {               // let every worker in turn set the rate
            List<Integer> willing = new ArrayList<>();
            for (int j = 0; j < quality.length; j++)             // and look through everyone else each time
                if ((long) wage[j] * quality[i] <= (long) wage[i] * quality[j]) willing.add(quality[j]);
            if (willing.size() < k) continue;
            Collections.sort(willing);
            long work = 0;
            for (int t = 0; t < k; t++) work += willing.get(t);
            best = Math.min(best, (double) work * wage[i] / quality[i]);
        }
        return best;
    }
}
