import java.util.*;

class Solution {
    public ListNode middle(ListNode head) {
        ListNode slow = head, fast = head;
        while (fast != null && fast.next != null) {      // fast covers twice the ground
            slow = slow.next;
            fast = fast.next.next;
        }
        return slow;
    }
}
