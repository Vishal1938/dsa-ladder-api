import java.util.*;

class Solution {
    public ListNode partition(ListNode head, int x) {
        ListNode lightHead = new ListNode(0), heavyHead = new ListNode(0);
        ListNode light = lightHead, heavy = heavyHead;
        for (ListNode c = head; c != null; c = c.next) {
            if (c.val < x) {
                light.next = c;
                light = c;
            } else {
                heavy.next = c;
                heavy = c;
            }
        }
        heavy.next = null;                      // the last heavy node may still point back into the light group
        light.next = heavyHead.next;
        return lightHead.next;
    }
}
