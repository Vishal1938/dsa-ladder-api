import java.util.*;

class Solution {
    public int rotatedMinDups(int[] nums) {
        int lo = 0, hi = nums.length - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] > nums[hi]) lo = mid + 1;
            else if (nums[mid] < nums[hi]) hi = mid;
            else hi--;                                          // a tie rules nothing out, so give up one slot
        }
        return nums[lo];
    }
}
