import java.util.*;

class Solution {
    public ListNode addReversed(ListNode a, ListNode b) {
        List<Integer> x = digits(a), y = digits(b);     // school addition in two arrays
        List<Integer> sum = new ArrayList<>();
        int carry = 0;
        for (int i = 0; i < Math.max(x.size(), y.size()) || carry != 0; i++) {
            int column = carry + (i < x.size() ? x.get(i) : 0) + (i < y.size() ? y.get(i) : 0);
            sum.add(column % 10);
            carry = column / 10;
        }
        while (sum.size() > 1 && sum.get(sum.size() - 1) == 0) sum.remove(sum.size() - 1);
        ListNode dummy = new ListNode(0), tail = dummy;
        for (int digit : sum) {
            tail.next = new ListNode(digit);
            tail = tail.next;
        }
        return dummy.next;
    }

    private List<Integer> digits(ListNode head) {
        List<Integer> out = new ArrayList<>();
        for (ListNode c = head; c != null; c = c.next) out.add(c.val);
        return out;
    }
}
