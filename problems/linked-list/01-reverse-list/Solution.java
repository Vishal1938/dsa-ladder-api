import java.util.*;

class Solution {
    public ListNode reverseList(ListNode head) {
        ListNode prev = null, cur = head;
        while (cur != null) {
            ListNode next = cur.next;               // save it: the very next line destroys this link
            cur.next = prev;
            prev = cur;
            cur = next;
        }
        return prev;
    }
}
