import java.util.*;

class Solution {
    public int[] removeInRange(int[] nums, int lo, int hi) {
        int write = 0;
        for (int read = 0; read < nums.length; read++)
            if (nums[read] < lo || nums[read] > hi) nums[write++] = nums[read];
        return Arrays.copyOf(nums, write);
    }
}
