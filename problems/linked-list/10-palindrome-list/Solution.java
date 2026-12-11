import java.util.*;

class Solution {
    public boolean isPalindromeList(ListNode head) {
        if (head == null || head.next == null) return true;
        ListNode slow = head, fast = head;
        while (fast.next != null && fast.next.next != null) {    // slow stops at the end of the first half
            slow = slow.next;
            fast = fast.next.next;
        }
        ListNode second = reverse(slow.next);
        boolean same = true;
        ListNode a = head, b = second;
        while (same && b != null) {                              // the second half is never the longer one
            if (a.val != b.val) same = false;
            a = a.next;
            b = b.next;
        }
        slow.next = reverse(second);                             // leave the chain as it was found
        return same;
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
