import java.util.*;

class Solution {
    public boolean hasPathSum(TreeNode root, int target) {
        return reaches(root, target);
    }

    /** Is there a path from here down to a leaf adding up to what is left? */
    private boolean reaches(TreeNode node, long left) {
        if (node == null) return false;
        left -= node.val;
        if (node.left == null && node.right == null) return left == 0;
        return reaches(node.left, left) || reaches(node.right, left);
    }
}
