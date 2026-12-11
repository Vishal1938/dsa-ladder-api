import java.util.*;

class Solution {
    public ListNode mergeTwo(ListNode a, ListNode b) {
        List<Integer> values = new ArrayList<>();           // pour both chains into one list and sort it
        for (ListNode c = a; c != null; c = c.next) values.add(c.val);
        for (ListNode c = b; c != null; c = c.next) values.add(c.val);
        Collections.sort(values);
        return build(values);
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
