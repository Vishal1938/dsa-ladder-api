import java.util.*;

class Solution {
    private int best = 0;

    public int diameter(TreeNode root) {
        best = 0;
        height(root);
        return best;
    }

    /** Height of this subtree, recording the best route that turns around at this node on the way. */
    private int height(TreeNode node) {
        if (node == null) return 0;
        int left = height(node.left), right = height(node.right);
        best = Math.max(best, left + right);
        return 1 + Math.max(left, right);
    }
}
