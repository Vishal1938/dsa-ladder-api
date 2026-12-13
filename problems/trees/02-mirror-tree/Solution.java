import java.util.*;

class Solution {
    public TreeNode invert(TreeNode root) {
        if (root == null) return null;
        TreeNode swap = root.left;
        root.left = root.right;
        root.right = swap;
        invert(root.left);
        invert(root.right);
        return root;
    }
}
