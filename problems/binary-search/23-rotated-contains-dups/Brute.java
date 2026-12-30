import java.util.*;

class Solution {
    public boolean rotatedContains(int[] nums, int target) {
        for (int x : nums) if (x == target) return true;
        return false;
    }
}
