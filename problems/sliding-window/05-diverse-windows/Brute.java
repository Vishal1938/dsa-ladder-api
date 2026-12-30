import java.util.*;

class Solution {
    public int countDiverseWindows(int[] nums, int k, int m) {
        int varied = 0;
        for (int start = 0; start + k <= nums.length; start++) {
            Set<Integer> seen = new HashSet<>();               // rebuilt from scratch for every stretch
            for (int t = 0; t < k; t++) seen.add(nums[start + t]);
            if (seen.size() >= m) varied++;
        }
        return varied;
    }
}
