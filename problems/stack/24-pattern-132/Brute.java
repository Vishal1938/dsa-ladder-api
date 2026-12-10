import java.util.*;

class Solution {
    public boolean has132(int[] nums) {
        for (int j = 0; j < nums.length; j++) {
            int smallest = Integer.MAX_VALUE;
            for (int i = 0; i < j; i++) smallest = Math.min(smallest, nums[i]);
            for (int k = j + 1; k < nums.length; k++)
                if (smallest < nums[k] && nums[k] < nums[j]) return true;
        }
        return false;
    }
}
