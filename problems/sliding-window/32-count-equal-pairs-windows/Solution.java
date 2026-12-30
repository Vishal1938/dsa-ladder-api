import java.util.*;

class Solution {
    public long countWithKEqualPairs(int[] nums, long k) {
        Map<Integer, Integer> count = new HashMap<>();
        long pairs = 0, total = 0;
        int left = 0;
        for (int r = 0; r < nums.length; r++) {
            pairs += count.merge(nums[r], 1, Integer::sum) - 1;    // it pairs with every copy already inside
            while (left <= r && pairs >= k) {                      // shrink to just past the last valid start
                int gone = nums[left++];
                pairs -= count.merge(gone, -1, Integer::sum);
            }
            total += left;                                         // every start before left is sociable
        }
        return total;
    }
}
