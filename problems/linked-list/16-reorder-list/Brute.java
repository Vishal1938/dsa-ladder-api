import java.util.*;

class Solution {
    public void reorder(ListNode head) {
        List<Integer> values = new ArrayList<>();
        for (ListNode c = head; c != null; c = c.next) values.add(c.val);
        List<Integer> woven = new ArrayList<>();
        for (int lo = 0, hi = values.size() - 1; lo <= hi; lo++, hi--) {
            woven.add(values.get(lo));
            if (lo != hi) woven.add(values.get(hi));
        }
        ListNode cur = head;                                        // write the values back into the same nodes
        for (int v : woven) {
            cur.val = v;
            cur = cur.next;
        }
    }
}
