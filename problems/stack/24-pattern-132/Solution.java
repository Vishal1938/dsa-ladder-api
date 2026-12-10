import java.util.*;

class Solution {
    public boolean has132(int[] nums) {
        int[] stack = new int[nums.length];
        int size = 0;
        long middle = Long.MIN_VALUE;               // best third value found so far, sweeping from the right
        for (int i = nums.length - 1; i >= 0; i--) {
            if (nums[i] < middle) return true;
            while (size > 0 && stack[size - 1] < nums[i]) middle = stack[--size];
            stack[size++] = nums[i];
        }
        return false;
    }
}
