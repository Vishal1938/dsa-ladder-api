import java.util.*;

class Solution {
    public ListNode rotateRight(ListNode head, int k) {
        if (head == null || head.next == null) return head;
        int n = 1;
        ListNode tail = head;
        while (tail.next != null) {
            tail = tail.next;
            n++;
        }
        int turns = k % n;
        if (turns == 0) return head;
        tail.next = head;                               // close it into a ring
        ListNode newTail = head;
        for (int i = 1; i < n - turns; i++) newTail = newTail.next;
        ListNode newHead = newTail.next;
        newTail.next = null;                            // and cut the ring open again
        return newHead;
    }
}
