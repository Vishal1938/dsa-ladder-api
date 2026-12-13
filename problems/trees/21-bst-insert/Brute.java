import java.util.*;

class Solution {
    public TreeNode insert(TreeNode root, int val) {
        if (root == null) return new TreeNode(val);          // the same walk, written as a recursion
        if (val < root.val) root.left = insert(root.left, val);
        else root.right = insert(root.right, val);
        return root;
    }
}
