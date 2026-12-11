import java.util.*;

class Solution {
    public ListNode mergeTwo(ListNode a, ListNode b) {
        ListNode dummy = new ListNode(0), tail = dummy;     // a node to hang the answer off, thrown away at the end
        while (a != null && b != null) {
            if (a.val <= b.val) {                           // <= so an equal node of a goes first
                tail.next = a;
                a = a.next;
            } else {
                tail.next = b;
                b = b.next;
            }
            tail = tail.next;
        }
        tail.next = a != null ? a : b;                      // whatever is left is already sorted
        return dummy.next;
    }
}
