import java.util.*;

class Solution {
    public ListNode partition(ListNode head, int x) {
        List<Integer> out = new ArrayList<>(), heavy = new ArrayList<>();
        for (ListNode c = head; c != null; c = c.next) {
            if (c.val < x) out.add(c.val);
            else heavy.add(c.val);
        }
        out.addAll(heavy);
        return build(out);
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
