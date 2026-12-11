import java.util.*;

class Solution {
    public ListNode reverseKGroup(ListNode head, int k) {
        ListNode dummy = new ListNode(0);
        dummy.next = head;
        ListNode groupPrev = dummy;                     // the node the next group hangs off
        while (true) {
            ListNode check = groupPrev;
            for (int i = 0; i < k && check != null; i++) check = check.next;
            if (check == null) break;                   // fewer than k nodes left: leave them alone
            ListNode prev = check.next, cur = groupPrev.next;
            ListNode groupTail = cur;                   // the group's first node becomes its last
            for (int i = 0; i < k; i++) {
                ListNode next = cur.next;
                cur.next = prev;
                prev = cur;
                cur = next;
            }
            groupPrev.next = prev;
            groupPrev = groupTail;
        }
        return dummy.next;
    }
}
