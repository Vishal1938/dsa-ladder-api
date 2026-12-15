import java.util.*;

class Solution {
    public long maxCapital(int k, int w, int[] profits, int[] capital) {
        Integer[] byCapital = new Integer[profits.length];
        for (int i = 0; i < byCapital.length; i++) byCapital[i] = i;
        Arrays.sort(byCapital, (p, q) -> Integer.compare(capital[p], capital[q]));
        PriorityQueue<Integer> affordable = new PriorityQueue<>(Comparator.reverseOrder());
        long have = w;
        int next = 0;
        for (int round = 0; round < k; round++) {
            while (next < byCapital.length && capital[byCapital[next]] <= have)
                affordable.add(profits[byCapital[next++]]);       // the set only ever grows
            if (affordable.isEmpty()) break;
            have += affordable.poll();
        }
        return have;
    }
}
