import java.util.*;

class Solution {
    public ListNode addForward(ListNode a, ListNode b) {
        List<Integer> x = digits(a), y = digits(b);     // school addition, right to left, in two arrays
        List<Integer> sum = new ArrayList<>();
        int carry = 0;
        for (int i = 0; i < Math.max(x.size(), y.size()) || carry != 0; i++) {
            int column = carry + (i < x.size() ? x.get(x.size() - 1 - i) : 0)
                               + (i < y.size() ? y.get(y.size() - 1 - i) : 0);
            sum.add(column % 10);
            carry = column / 10;
        }
        Collections.reverse(sum);                       // built units first, wanted the other way round
        int from = 0;
        while (from < sum.size() - 1 && sum.get(from) == 0) from++;
        ListNode dummy = new ListNode(0), tail = dummy;
        for (int digit : sum.subList(from, sum.size())) {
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
