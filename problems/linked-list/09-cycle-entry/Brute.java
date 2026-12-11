import java.util.*;

class Solution {
    public int cycleEntryValue(ListNode head) {
        Set<ListNode> seen = new HashSet<>();       // the first node seen twice is where the loop closes
        for (ListNode c = head; c != null; c = c.next) if (!seen.add(c)) return c.val;
        return -1;
    }
}
