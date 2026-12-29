import java.util.*;

class Solution {
    public int majorityOrNone(int[] nums) {
        Map<Integer, Integer> votes = new HashMap<>();           // the map the rung is trying to do without
        for (int x : nums) votes.merge(x, 1, Integer::sum);
        for (Map.Entry<Integer, Integer> e : votes.entrySet())
            if ((long) e.getValue() * 2 > nums.length) return e.getKey();
        return -1;
    }
}
