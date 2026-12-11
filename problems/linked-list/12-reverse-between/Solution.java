import java.util.*;

class Solution {
    public ListNode reverseBetween(ListNode head, int left, int right) {
        ListNode dummy = new ListNode(0);
        dummy.next = head;
        ListNode before = dummy;
        for (int i = 1; i < left; i++) before = before.next;        // the node just in front of the stretch
        ListNode prev = null, cur = before.next;
        for (int i = left; i <= right; i++) {
            ListNode next = cur.next;
            cur.next = prev;
            prev = cur;
            cur = next;
        }
        before.next.next = cur;                                     // old first node of the stretch is now its last
        before.next = prev;                                         // and prev is the stretch's new first node
        return dummy.next;
    }
}
