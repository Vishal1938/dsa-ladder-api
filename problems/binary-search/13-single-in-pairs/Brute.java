import java.util.*;

class Solution {
    public int singleInPairs(int[] sorted) {
        for (int i = 0; i < sorted.length; i++) {
            boolean left = i > 0 && sorted[i - 1] == sorted[i];
            boolean right = i + 1 < sorted.length && sorted[i + 1] == sorted[i];
            if (!left && !right) return sorted[i];
        }
        return sorted[0];
    }
}
