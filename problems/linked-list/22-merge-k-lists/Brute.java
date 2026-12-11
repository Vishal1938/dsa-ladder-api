import java.util.*;

class Solution {
    public ListNode mergeK(ListNode[] lists) {
        ListNode all = null;
        for (ListNode list : lists) all = merge(all, list);     // walks everything merged so far, every single time
        return all;
    }

    private ListNode merge(ListNode a, ListNode b) {
        ListNode dummy = new ListNode(0), tail = dummy;
        while (a != null && b != null) {
            if (a.val <= b.val) {
                tail.next = a;
                a = a.next;
            } else {
                tail.next = b;
                b = b.next;
            }
            tail = tail.next;
        }
        tail.next = a != null ? a : b;
        return dummy.next;
    }
}
