import java.util.*;

class Solution {
    public boolean isPalindromeList(ListNode head) {
        List<Integer> values = new ArrayList<>();                // copy it all out and walk from both ends
        for (ListNode c = head; c != null; c = c.next) values.add(c.val);
        for (int i = 0, j = values.size() - 1; i < j; i++, j--)
            if (!values.get(i).equals(values.get(j))) return false;
        return true;
    }
}
