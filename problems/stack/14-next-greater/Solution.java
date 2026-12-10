import java.util.*;

class Solution {
    public int[] nextGreater(int[] nums) {
        int[] answer = new int[nums.length];
        int[] waiting = new int[nums.length];       // positions whose answer is still unknown
        int size = 0;
        for (int i = 0; i < nums.length; i++) {
            while (size > 0 && nums[waiting[size - 1]] < nums[i]) answer[waiting[--size]] = nums[i];
            waiting[size++] = i;
        }
        while (size > 0) answer[waiting[--size]] = -1;
        return answer;
    }
}
