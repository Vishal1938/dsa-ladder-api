import java.util.*;

class Solution {
    public ListNode removeAllRepeats(ListNode head) {
        ListNode dummy = new ListNode(0);
        dummy.next = head;
        ListNode prev = dummy, cur = head;
        while (cur != null) {
            if (cur.next != null && cur.next.val == cur.val) {
                int repeated = cur.val;
                while (cur != null && cur.val == repeated) cur = cur.next;  // walk off the end of the whole run
                prev.next = cur;
            } else {
                prev = cur;
                cur = cur.next;
            }
        }
        return dummy.next;
    }
}
