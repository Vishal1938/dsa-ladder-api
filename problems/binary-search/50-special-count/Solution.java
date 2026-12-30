import java.util.*;

class Solution {
    public int specialCount(int[] nums) {
        Arrays.sort(nums);
        int n = nums.length;
        // how many are at least x falls as x rises, so x minus that count rises: one crossing at most
        int lo = 1, hi = n;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (atLeast(nums, mid) <= mid) hi = mid;
            else lo = mid + 1;
        }
        return atLeast(nums, lo) == lo ? lo : -1;
    }

    private int atLeast(int[] sorted, int x) {
        int lo = 0, hi = sorted.length;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (sorted[mid] >= x) hi = mid;
            else lo = mid + 1;
        }
        return sorted.length - lo;
    }
}
