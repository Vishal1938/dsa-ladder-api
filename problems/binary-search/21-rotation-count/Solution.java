import java.util.*;

class Solution {
    public int rotationCount(int[] nums) {
        int lo = 0, hi = nums.length - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            // a middle above the last value means the wrap, and so the smallest, is further right
            if (nums[mid] > nums[hi]) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }
}
