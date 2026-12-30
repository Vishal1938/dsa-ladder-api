import java.util.*;

class Solution {
    public int[] rotatedSearchAll(int[] nums, int[] targets) {
        int[] out = new int[targets.length];
        for (int q = 0; q < targets.length; q++) out[q] = search(nums, targets[q]);
        return out;
    }

    private int search(int[] nums, int target) {
        int lo = 0, hi = nums.length - 1;
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] == target) return mid;
            if (nums[lo] <= nums[mid]) {                      // the left half is in order
                if (target >= nums[lo] && target < nums[mid]) hi = mid - 1;
                else lo = mid + 1;
            } else {                                          // the right half is in order
                if (target > nums[mid] && target <= nums[hi]) lo = mid + 1;
                else hi = mid - 1;
            }
        }
        return -1;
    }
}
