import java.util.*;

class Solution {
    public int rotationCount(int[] nums) {
        int at = 0;
        for (int i = 1; i < nums.length; i++)                   // look at every number to find the smallest
            if (nums[i] < nums[at]) at = i;
        return at;
    }
}
