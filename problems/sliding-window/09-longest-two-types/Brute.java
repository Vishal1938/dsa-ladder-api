import java.util.*;

class Solution {
    public int longestTwoTypes(int[] items) {
        int best = 0;
        for (int i = 0; i < items.length; i++) {
            Set<Integer> kinds = new HashSet<>();
            for (int j = i; j < items.length; j++) {
                kinds.add(items[j]);
                if (kinds.size() > 2) break;
                best = Math.max(best, j - i + 1);
            }
        }
        return best;
    }
}
