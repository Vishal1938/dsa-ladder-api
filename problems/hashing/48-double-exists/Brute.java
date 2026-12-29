import java.util.*;

class Solution {
    public boolean hasDouble(int[] nums) {
        for (int i = 0; i < nums.length; i++)
            for (int j = 0; j < nums.length; j++)
                if (i != j && nums[i] == 2L * nums[j]) return true;
        return false;
    }
}
