import java.util.*;

class Solution {
    public int[] pairWithDiff(int[] nums, int d) {
        Map<Long, Integer> firstAt = new HashMap<>();
        for (int j = 0; j < nums.length; j++) {
            long x = nums[j];
            Integer below = firstAt.get(x - d);           // a reading d under this one,
            Integer above = firstAt.get(x + d);           // or one d over it
            int best = -1;
            if (below != null) best = below;
            if (above != null && (best < 0 || above < best)) best = above;
            if (best >= 0) return new int[]{best, j};
            firstAt.putIfAbsent(x, j);                    // the earliest index wins the tie, so keep the first
        }
        return new int[]{-1, -1};
    }
}
