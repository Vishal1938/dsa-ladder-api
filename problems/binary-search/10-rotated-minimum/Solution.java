import java.util.*;

class Solution {
    public int rotatedMin(int[] nums) {
        int lo = 0, hi = nums.length - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] > nums[hi]) lo = mid + 1;   // the turn is to the right of mid
            else hi = mid;
        }
        return nums[lo];
    }
}
