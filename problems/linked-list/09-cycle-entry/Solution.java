import java.util.*;

class Solution {
    public int cycleEntryValue(ListNode head) {
        ListNode slow = head, fast = head;
        while (fast != null && fast.next != null) {
            slow = slow.next;
            fast = fast.next.next;
            if (slow == fast) {
                // fast has walked exactly one whole number of laps more than slow, so the distance from the
                // meeting point to the entry is the same as the distance from the head to the entry
                ListNode fromHead = head;
                while (fromHead != slow) {
                    fromHead = fromHead.next;
                    slow = slow.next;
                }
                return fromHead.val;
            }
        }
        return -1;
    }
}
