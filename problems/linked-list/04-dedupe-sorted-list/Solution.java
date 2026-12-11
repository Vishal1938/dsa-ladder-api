import java.util.*;

class Solution {
    public ListNode dedupeSorted(ListNode head) {
        ListNode cur = head;
        while (cur != null) {
            while (cur.next != null && cur.next.val == cur.val) cur.next = cur.next.next;   // skip the copies
            cur = cur.next;
        }
        return head;
    }
}
