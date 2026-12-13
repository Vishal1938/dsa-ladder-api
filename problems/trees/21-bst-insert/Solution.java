import java.util.*;

class Solution {
    public TreeNode insert(TreeNode root, int val) {
        TreeNode fresh = new TreeNode(val);
        if (root == null) return fresh;
        TreeNode at = root;
        while (true) {
            if (val < at.val) {
                if (at.left == null) {
                    at.left = fresh;
                    return root;
                }
                at = at.left;
            } else {
                if (at.right == null) {
                    at.right = fresh;
                    return root;
                }
                at = at.right;
            }
        }
    }
}
