import java.util.*;

class Solution {
    public void prevPermutation(int[] nums) {
        // flipping the sign of every value flips the order, so the previous arrangement
        // of nums is the next arrangement of its negation
        for (int i = 0; i < nums.length; i++) nums[i] = -nums[i];
        nextPermutation(nums);
        for (int i = 0; i < nums.length; i++) nums[i] = -nums[i];
    }

    private void nextPermutation(int[] nums) {
        int n = nums.length, i = n - 2;
        while (i >= 0 && nums[i] >= nums[i + 1]) i--;
        if (i >= 0) {
            int j = n - 1;
            while (nums[j] <= nums[i]) j--;
            int t = nums[i];
            nums[i] = nums[j];
            nums[j] = t;
        }
        for (int from = i + 1, to = n - 1; from < to; from++, to--) {
            int t = nums[from];
            nums[from] = nums[to];
            nums[to] = t;
        }
    }
}
