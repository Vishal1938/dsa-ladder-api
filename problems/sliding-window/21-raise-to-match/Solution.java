import java.util.*;

class Solution {
    public int maxFrequency(int[] nums, long ops) {
        Arrays.sort(nums);
        long sum = 0;
        int left = 0, best = 1;
        for (int r = 0; r < nums.length; r++) {
            sum += nums[r];
            // lifting the whole window up to nums[r] costs this, since nums[r] is its largest
            while ((long) nums[r] * (r - left + 1) - sum > ops) sum -= nums[left++];
            best = Math.max(best, r - left + 1);
        }
        return best;
    }
}
