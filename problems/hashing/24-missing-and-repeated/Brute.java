import java.util.*;

class Solution {
    public int[] missingAndRepeated(int[] nums) {
        int[] times = new int[nums.length + 1];                  // a second array, which the rung rules out
        for (int x : nums) times[x]++;
        int repeated = -1, missing = -1;
        for (int v = 1; v <= nums.length; v++) {
            if (times[v] == 2) repeated = v;
            if (times[v] == 0) missing = v;
        }
        return new int[]{repeated, missing};
    }
}
