import java.util.*;

class Solution {
    public int maxTwinSum(ListNode head) {
        ListNode slow = head, fast = head;
        while (fast != null && fast.next != null) {      // an even length leaves slow on the back half's first node
            slow = slow.next;
            fast = fast.next.next;
        }
        ListNode back = reverse(slow);
        int best = 0;
        for (ListNode a = head, b = back; b != null; a = a.next, b = b.next) best = Math.max(best, a.val + b.val);
        return best;
    }

    /** Reverses a chain and returns its new first node. */
    private ListNode reverse(ListNode head) {
        ListNode prev = null, cur = head;
        while (cur != null) {
            ListNode next = cur.next;
            cur.next = prev;
            prev = cur;
            cur = next;
        }
        return prev;
    }
}
