import java.util.*;

class Solution {
    public int missingFromSorted(int[] nums) {
        for (int i = 0; i < nums.length; i++)                   // walk until the ticket stops matching
            if (nums[i] != i) return i;
        return nums.length;
    }
}
