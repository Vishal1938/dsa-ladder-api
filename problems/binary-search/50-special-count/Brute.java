import java.util.*;

class Solution {
    public int specialCount(int[] nums) {
        for (int x = 1; x <= nums.length; x++) {                // try every x, counting from scratch
            int atLeast = 0;
            for (int v : nums) if (v >= x) atLeast++;
            if (atLeast == x) return x;
        }
        return -1;
    }
}
