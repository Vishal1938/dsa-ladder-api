import java.util.*;

class Solution {
    public ListNode removeAll(ListNode head, int val) {
        List<Integer> kept = new ArrayList<>();
        for (ListNode c = head; c != null; c = c.next) if (c.val != val) kept.add(c.val);
        return build(kept);
    }

    /** A fresh chain holding these values, in this order. */
    private ListNode build(List<Integer> values) {
        ListNode dummy = new ListNode(0), tail = dummy;
        for (int v : values) {
            tail.next = new ListNode(v);
            tail = tail.next;
        }
        return dummy.next;
    }
}
