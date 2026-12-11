import java.util.*;

class Solution {
    public ListNode middle(ListNode head) {
        int n = 0;                                       // count first, then walk half of it: two passes
        for (ListNode c = head; c != null; c = c.next) n++;
        ListNode cur = head;
        for (int i = 0; i < n / 2; i++) cur = cur.next;
        return cur;
    }
}
