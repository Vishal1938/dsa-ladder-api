import java.util.*;

class Solution {
    public void prevPermutation(int[] nums) {
        int n = nums.length, i = n - 2;
        while (i >= 0 && nums[i] <= nums[i + 1]) i--;             // the last place that can be made smaller
        if (i >= 0) {
            int j = n - 1;
            while (nums[j] >= nums[i]) j--;                       // the largest value still below it
            int t = nums[i];
            nums[i] = nums[j];
            nums[j] = t;
        }
        for (int from = i + 1, to = n - 1; from < to; from++, to--) {   // then the biggest possible tail
            int t = nums[from];
            nums[from] = nums[to];
            nums[to] = t;
        }
    }
}
