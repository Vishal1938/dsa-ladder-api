import java.util.*;

class Solution {
    public ListNode mergeK(ListNode[] lists) {
        PriorityQueue<ListNode> fronts = new PriorityQueue<>((p, q) -> Integer.compare(p.val, q.val));
        for (ListNode list : lists) if (list != null) fronts.add(list);      // at most k nodes are ever in the heap
        ListNode dummy = new ListNode(0), tail = dummy;
        while (!fronts.isEmpty()) {
            ListNode smallest = fronts.poll();
            tail.next = smallest;
            tail = smallest;
            if (smallest.next != null) fronts.add(smallest.next);            // that chain's new front
        }
        tail.next = null;
        return dummy.next;
    }
}
