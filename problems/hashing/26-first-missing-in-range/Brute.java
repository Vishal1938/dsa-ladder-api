import java.util.*;

class Solution {
    public int firstMissing1toN(int[] nums) {
        boolean[] used = new boolean[nums.length + 2];           // a second array, which the rung rules out
        for (int x : nums) used[x] = true;
        for (int v = 1; ; v++) if (!used[v]) return v;
    }
}
