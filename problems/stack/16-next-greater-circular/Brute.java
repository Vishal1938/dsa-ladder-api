import java.util.*;

class Solution {
    public int[] nextGreaterCircular(int[] nums) {
        int n = nums.length;
        int[] answer = new int[n];
        for (int i = 0; i < n; i++) {
            answer[i] = -1;
            for (int step = 1; step < n; step++) {
                int j = (i + step) % n;
                if (nums[j] > nums[i]) { answer[i] = nums[j]; break; }
            }
        }
        return answer;
    }
}
