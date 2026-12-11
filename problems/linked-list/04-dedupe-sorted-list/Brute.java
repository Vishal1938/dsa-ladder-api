import java.util.*;

class Solution {
    public ListNode dedupeSorted(ListNode head) {
        List<Integer> kept = new ArrayList<>();
        for (ListNode c = head; c != null; c = c.next)
            if (kept.isEmpty() || kept.get(kept.size() - 1) != c.val) kept.add(c.val);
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
