import java.util.*;

class Solution {
    public boolean nearbyDuplicate(int[] nums, int k) {
        Map<Integer, Integer> lastAt = new HashMap<>();
        for (int j = 0; j < nums.length; j++) {
            Integer seen = lastAt.put(nums[j], j);       // put hands back the index this id had before
            if (seen != null && j - seen <= k) return true;
        }
        return false;
    }
}
