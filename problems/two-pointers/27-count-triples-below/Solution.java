import java.util.*;

class Solution {
    public long countTriplesBelow(int[] nums, long target) {
        Arrays.sort(nums);
        long triples = 0;
        for (int i = 0; i < nums.length - 2; i++) {
            int left = i + 1, right = nums.length - 1;
            while (left < right) {
                if ((long) nums[i] + nums[left] + nums[right] < target) {
                    triples += right - left;                     // left fits with everything up to right
                    left++;
                } else right--;
            }
        }
        return triples;
    }
}
