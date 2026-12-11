import java.util.*;

class Solution {
    public ListNode addReversed(ListNode a, ListNode b) {
        ListNode dummy = new ListNode(0), tail = dummy, lastReal = dummy;
        int carry = 0;
        while (a != null || b != null || carry != 0) {
            int sum = carry;
            if (a != null) {
                sum += a.val;
                a = a.next;
            }
            if (b != null) {
                sum += b.val;
                b = b.next;
            }
            tail.next = new ListNode(sum % 10);
            tail = tail.next;
            if (tail.val != 0) lastReal = tail;         // where the number really stops
            carry = sum / 10;
        }
        if (lastReal == dummy) return new ListNode(0);  // every column came out 0
        lastReal.next = null;                           // drop the leading zeros the inputs brought with them
        return dummy.next;
    }
}
