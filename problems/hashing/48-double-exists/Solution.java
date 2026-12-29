import java.util.*;

class Solution {
    public boolean hasDouble(int[] nums) {
        Set<Long> seen = new HashSet<>();
        for (int value : nums) {
            long x = value;
            if (seen.contains(2 * x)) return true;               // something twice this came earlier
            if (x % 2 == 0 && seen.contains(x / 2)) return true; // or this is twice something earlier
            seen.add(x);
        }
        return false;
    }
}
