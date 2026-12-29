import java.util.*;

class Solution {
    public int minMaxPairSum(int[] nums) {
        Arrays.sort(nums);
        int worst = 0;
        for (int left = 0, right = nums.length - 1; left < right; left++, right--)
            worst = Math.max(worst, nums[left] + nums[right]);
        return worst;
    }
}
