import java.util.*;

class Solution {
    public boolean hasCycle(ListNode head) {
        Set<ListNode> seen = new HashSet<>();       // remember every node, which costs memory for the whole chain
        for (ListNode c = head; c != null; c = c.next) if (!seen.add(c)) return true;
        return false;
    }
}
