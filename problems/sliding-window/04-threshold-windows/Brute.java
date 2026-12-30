import java.util.*;

class Solution {
    public int countWindowsAtLeast(int[] nums, int k, int threshold) {
        int good = 0;
        for (int i = 0; i + k <= nums.length; i++) {
            long sum = 0;
            for (int j = i; j < i + k; j++) sum += nums[j];
            if (sum >= (long) threshold * k) good++;
        }
        return good;
    }
}
