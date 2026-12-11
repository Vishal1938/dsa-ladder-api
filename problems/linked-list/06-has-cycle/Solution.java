import java.util.*;

class Solution {
    public boolean hasCycle(ListNode head) {
        ListNode slow = head, fast = head;
        while (fast != null && fast.next != null) {
            slow = slow.next;
            fast = fast.next.next;
            if (slow == fast) return true;          // the gap shrinks by one a step, so on a loop they must collide
        }
        return false;                               // fast ran off the end: the chain is straight
    }
}
