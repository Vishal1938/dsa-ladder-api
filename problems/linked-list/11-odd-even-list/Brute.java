import java.util.*;

class Solution {
    public ListNode oddEven(ListNode head) {
        List<Integer> values = new ArrayList<>();
        for (ListNode c = head; c != null; c = c.next) values.add(c.val);
        List<Integer> out = new ArrayList<>();
        for (int i = 0; i < values.size(); i += 2) out.add(values.get(i));
        for (int i = 1; i < values.size(); i += 2) out.add(values.get(i));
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
