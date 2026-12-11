import java.util.*;

class Solution {
    public ListNode reverseBetween(ListNode head, int left, int right) {
        List<Integer> values = values(head);
        Collections.reverse(values.subList(left - 1, right));       // reverse the slice in the copy
        return build(values);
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
