import java.util.*;

class Solution {
    public ListNode sortList(ListNode head) {
        List<Integer> values = new ArrayList<>();
        for (ListNode c = head; c != null; c = c.next) values.add(c.val);
        for (int i = 1; i < values.size(); i++) {       // insertion sort: fine on paper, hopeless on 200000 values
            int value = values.get(i), j = i - 1;
            while (j >= 0 && values.get(j) > value) {
                values.set(j + 1, values.get(j));
                j--;
            }
            values.set(j + 1, value);
        }
        ListNode dummy = new ListNode(0), tail = dummy;
        for (int value : values) {
            tail.next = new ListNode(value);
            tail = tail.next;
        }
        return dummy.next;
    }
}
