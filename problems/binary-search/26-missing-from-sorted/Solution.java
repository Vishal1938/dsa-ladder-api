import java.util.*;

class Solution {
    public int missingFromSorted(int[] nums) {
        int lo = 0, hi = nums.length;
        while (lo < hi) {                                       // the first slot whose ticket is not its index
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] != mid) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }
}
