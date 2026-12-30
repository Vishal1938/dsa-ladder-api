import java.util.*;

class Solution {
    public int[] firstNegative(int[] nums, int k) {
        int[] out = new int[nums.length - k + 1];
        Deque<Integer> debits = new ArrayDeque<>();            // indexes of debits, oldest at the front
        for (int r = 0; r < nums.length; r++) {
            if (nums[r] < 0) debits.addLast(r);
            while (!debits.isEmpty() && debits.peekFirst() <= r - k) debits.pollFirst();
            if (r >= k - 1) out[r - k + 1] = debits.isEmpty() ? 0 : nums[debits.peekFirst()];
        }
        return out;
    }
}
