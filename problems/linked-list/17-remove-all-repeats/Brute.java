import java.util.*;

class Solution {
    public ListNode removeAllRepeats(ListNode head) {
        List<Integer> values = new ArrayList<>();
        for (ListNode c = head; c != null; c = c.next) values.add(c.val);
        Map<Integer, Integer> copies = new HashMap<>();         // count every value, ignoring that the chain is sorted
        for (int value : values) copies.merge(value, 1, Integer::sum);
        List<Integer> kept = new ArrayList<>();
        for (int value : values) if (copies.get(value) == 1) kept.add(value);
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
