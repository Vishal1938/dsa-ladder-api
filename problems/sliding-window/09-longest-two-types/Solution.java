import java.util.*;

class Solution {
    public int longestTwoTypes(int[] items) {
        Map<Integer, Integer> inside = new HashMap<>();
        int left = 0, best = 0;
        for (int r = 0; r < items.length; r++) {
            inside.merge(items[r], 1, Integer::sum);
            while (inside.size() > 2) {
                int out = items[left++];
                if (inside.merge(out, -1, Integer::sum) == 0) inside.remove(out);
            }
            best = Math.max(best, r - left + 1);
        }
        return best;
    }
}
