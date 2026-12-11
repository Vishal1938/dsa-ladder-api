import java.util.*;

class Solution {
    public ListNode swapPairs(ListNode head) {
        ListNode dummy = new ListNode(0);
        dummy.next = head;
        ListNode before = dummy;
        while (before.next != null && before.next.next != null) {
            ListNode first = before.next, second = first.next;
            first.next = second.next;           // three links: round the pair, and the one pointing into it
            second.next = first;
            before.next = second;
            before = first;                     // first is now the back of the swapped pair
        }
        return dummy.next;
    }
}
