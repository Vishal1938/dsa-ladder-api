import java.util.*;

class Solution {
    public int[] nextGreaterCircular(int[] nums) {
        int n = nums.length;
        int[] answer = new int[n];
        Arrays.fill(answer, -1);
        int[] waiting = new int[n];
        int size = 0;
        for (int step = 0; step < 2 * n; step++) {
            int i = step % n;
            while (size > 0 && nums[waiting[size - 1]] < nums[i]) answer[waiting[--size]] = nums[i];
            if (step < n) waiting[size++] = i;      // only the first lap adds new positions
        }
        return answer;
    }
}
