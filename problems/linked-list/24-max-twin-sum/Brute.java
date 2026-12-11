import java.util.*;

class Solution {
    public int maxTwinSum(ListNode head) {
        List<Integer> values = new ArrayList<>();        // copy it out and index from both ends
        for (ListNode c = head; c != null; c = c.next) values.add(c.val);
        int best = 0;
        for (int i = 0; i < values.size() / 2; i++)
            best = Math.max(best, values.get(i) + values.get(values.size() - 1 - i));
        return best;
    }
}
