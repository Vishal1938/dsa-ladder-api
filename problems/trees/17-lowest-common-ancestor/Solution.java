import java.util.*;

class Solution {
    public int lca(TreeNode root, int p, int q) {
        return meet(root, p, q).val;
    }

    /** Either of the two if this subtree holds just one, the meeting point if it holds both, else null. */
    private TreeNode meet(TreeNode node, int p, int q) {
        if (node == null) return null;
        if (node.val == p || node.val == q) return node;     // an ancestor of the other counts as the answer
        TreeNode left = meet(node.left, p, q), right = meet(node.right, p, q);
        if (left != null && right != null) return node;      // one came from each side
        return left != null ? left : right;
    }
}
