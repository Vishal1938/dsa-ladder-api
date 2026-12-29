import java.util.*;

class Solution {
    public boolean nearbyDuplicate(int[] nums, int k) {
        for (int i = 0; i < nums.length; i++)
            for (int j = i + 1; j < nums.length; j++)
                if (j - i <= k && nums[i] == nums[j]) return true;
        return false;
    }
}
