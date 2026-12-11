import java.util.*;

class Solution {
    public ListNode deleteMiddle(ListNode head) {
        if (head.next == null) return null;             // one node, and it is the middle
        ListNode before = head, fast = head.next.next;  // fast starts two nodes along: that is the step of delay
        while (fast != null && fast.next != null) {
            before = before.next;
            fast = fast.next.next;
        }
        before.next = before.next.next;
        return head;
    }
}
