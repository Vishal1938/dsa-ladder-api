import java.util.*;

class Solution {
    public boolean isValidBST(TreeNode root) {
        return inside(root, Long.MIN_VALUE, Long.MAX_VALUE);
    }

    /** Is every value in this subtree strictly between low and high? */
    private boolean inside(TreeNode node, long low, long high) {
        if (node == null) return true;
        if (node.val <= low || node.val >= high) return false;
        return inside(node.left, low, node.val) && inside(node.right, node.val, high);
    }
}
