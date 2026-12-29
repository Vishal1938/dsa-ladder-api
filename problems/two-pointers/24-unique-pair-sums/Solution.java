import java.util.*;

class Solution {
    public List<List<Integer>> uniquePairs(int[] nums, int target) {
        Arrays.sort(nums);
        List<List<Integer>> out = new ArrayList<>();
        int left = 0, right = nums.length - 1;
        while (left < right) {
            long sum = (long) nums[left] + nums[right];
            if (sum < target) left++;
            else if (sum > target) right--;
            else {
                out.add(List.of(nums[left], nums[right]));
                int low = nums[left], high = nums[right];
                while (left < right && nums[left] == low) left++;      // past every copy of this value
                while (left < right && nums[right] == high) right--;
            }
        }
        return out;
    }
}
