import java.util.*;

class Solution {
    public ListNode addForward(ListNode a, ListNode b) {
        ListNode x = reverse(a), y = reverse(b);        // units digit first, as in the previous rung
        ListNode sum = null;
        int carry = 0;
        while (x != null || y != null || carry != 0) {
            int column = carry;
            if (x != null) {
                column += x.val;
                x = x.next;
            }
            if (y != null) {
                column += y.val;
                y = y.next;
            }
            ListNode node = new ListNode(column % 10);
            node.next = sum;                            // putting each digit in front is the reversal back
            sum = node;
            carry = column / 10;
        }
        while (sum.next != null && sum.val == 0) sum = sum.next;    // no leading zeros
        return sum;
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
