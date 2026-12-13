import java.util.*;

class Solution {
    private long best;

    public long maxPathSum(TreeNode root) {
        best = Long.MIN_VALUE;
        oneSided(root);
        return best;
    }

    /** The best total of a path that starts at this node and only goes down, or 0 for "take nothing". */
    private long oneSided(TreeNode node) {
        if (node == null) return 0;
        long left = Math.max(0, oneSided(node.left));        // a losing side is better left out
        long right = Math.max(0, oneSided(node.right));
        best = Math.max(best, node.val + left + right);      // the path that turns around here
        return node.val + Math.max(left, right);
    }
}
