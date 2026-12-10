import java.util.*;

class Solution {
    public int[] nextGreater(int[] nums) {
        int[] answer = new int[nums.length];
        for (int i = 0; i < nums.length; i++) {
            answer[i] = -1;
            for (int j = i + 1; j < nums.length; j++)
                if (nums[j] > nums[i]) { answer[i] = nums[j]; break; }
        }
        return answer;
    }
}
