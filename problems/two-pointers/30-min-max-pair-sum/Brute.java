import java.util.*;

class Solution {
    public int minMaxPairSum(int[] nums) {
        boolean[] taken = new boolean[nums.length];
        return best(nums, taken, 0);
    }

    // try every way of pairing the members up and keep the kindest worst pair
    private int best(int[] nums, boolean[] taken, int paired) {
        int first = -1;
        for (int i = 0; i < nums.length; i++)
            if (!taken[i]) { first = i; break; }
        if (first < 0) return 0;
        taken[first] = true;
        int answer = Integer.MAX_VALUE;
        for (int j = first + 1; j < nums.length; j++) {
            if (taken[j]) continue;
            taken[j] = true;
            answer = Math.min(answer, Math.max(nums[first] + nums[j], best(nums, taken, paired + 1)));
            taken[j] = false;
        }
        taken[first] = false;
        return answer;
    }
}
