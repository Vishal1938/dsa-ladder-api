import java.util.*;

class Solution {
    public ListNode removeAll(ListNode head, int val) {
        ListNode dummy = new ListNode(0);
        dummy.next = head;
        ListNode prev = dummy;
        while (prev.next != null) {
            if (prev.next.val == val) prev.next = prev.next.next;   // unhook, and stay where you are
            else prev = prev.next;
        }
        return dummy.next;
    }
}
