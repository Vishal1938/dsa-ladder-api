import java.util.*;

class Solution {
    public int minOpsFromEnds(int[] nums, int x) {
        long total = 0;
        for (int v : nums) total += v;
        long want = total - x;
        if (want < 0) return -1;
        int left = 0, longest = -1;
        long sum = 0;
        for (int r = 0; r < nums.length; r++) {
            sum += nums[r];
            while (sum > want && left <= r) sum -= nums[left++];
            if (sum == want) longest = Math.max(longest, r - left + 1);
        }
        return longest < 0 ? -1 : nums.length - longest;
    }
}
