import java.util.*;

class Solution {
    public int majorityOrNone(int[] nums) {
        int candidate = nums[0], votes = 0;
        for (int x : nums) {                                     // the vote narrows it to one possibility
            if (votes == 0) candidate = x;
            votes += x == candidate ? 1 : -1;
        }
        int times = 0;
        for (int x : nums) if (x == candidate) times++;          // and now check that possibility really won
        return (long) times * 2 > nums.length ? candidate : -1;
    }
}
