import java.util.*;

class Solution {
    public void reorder(ListNode head) {
        if (head == null || head.next == null) return;
        ListNode slow = head, fast = head;
        while (fast.next != null && fast.next.next != null) {       // slow ends at the back of the first half
            slow = slow.next;
            fast = fast.next.next;
        }
        ListNode second = reverse(slow.next);
        slow.next = null;                                           // cut the chain in two
        ListNode a = head, b = second;
        while (b != null) {                                         // weave the reversed back half into the front
            ListNode nextA = a.next, nextB = b.next;
            a.next = b;
            b.next = nextA;
            a = nextA;
            b = nextB;
        }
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
