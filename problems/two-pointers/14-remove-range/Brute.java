import java.util.*;

class Solution {
    public int[] removeInRange(int[] nums, int lo, int hi) {
        int n = nums.length, i = 0;
        while (i < n) {
            if (nums[i] >= lo && nums[i] <= hi) {
                for (int j = i; j < n - 1; j++) nums[j] = nums[j + 1];   // delete it and close the gap
                n--;
            } else i++;
        }
        return Arrays.copyOf(nums, n);
    }
}
