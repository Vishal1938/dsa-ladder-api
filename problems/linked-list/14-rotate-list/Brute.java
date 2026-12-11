import java.util.*;

class Solution {
    public ListNode rotateRight(ListNode head, int k) {
        List<Integer> values = values(head);
        if (values.isEmpty()) return null;
        int turns = k % values.size();
        List<Integer> out = new ArrayList<>();
        for (int i = 0; i < values.size(); i++) out.add(values.get((i - turns + values.size()) % values.size()));
        return build(out);
    }

    /** The values of the chain, from the front. */
    private List<Integer> values(ListNode head) {
        List<Integer> out = new ArrayList<>();
        for (ListNode c = head; c != null; c = c.next) out.add(c.val);
        return out;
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
