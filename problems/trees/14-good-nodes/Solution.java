import java.util.*;

class Solution {
    public int goodNodes(TreeNode root) {
        return count(root, Long.MIN_VALUE);
    }

    /** How many good nodes are at or below this one, given the best value seen on the way here. */
    private int count(TreeNode node, long best) {
        if (node == null) return 0;
        int good = node.val >= best ? 1 : 0;
        long now = Math.max(best, node.val);
        return good + count(node.left, now) + count(node.right, now);
    }
}
