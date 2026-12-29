import java.util.*;

class Solution {
    public long countTriplesBelow(int[] nums, long target) {
        long triples = 0;
        for (int i = 0; i < nums.length; i++)
            for (int j = i + 1; j < nums.length; j++)
                for (int k = j + 1; k < nums.length; k++)
                    if ((long) nums[i] + nums[j] + nums[k] < target) triples++;
        return triples;
    }
}
