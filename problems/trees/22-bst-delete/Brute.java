import java.util.*;

class Solution {
    public TreeNode delete(TreeNode root, int key) {
        // the same three cases, found and rewired with an explicit parent instead of by recursion
        TreeNode guard = new TreeNode(0);
        guard.left = root;
        TreeNode parent = guard, node = root;
        boolean onLeft = true;
        while (node != null && node.val != key) {
            parent = node;
            if (key < node.val) {
                node = node.left;
                onLeft = true;
            } else {
                node = node.right;
                onLeft = false;
            }
        }
        if (node == null) return guard.left;
        if (node.left != null && node.right != null) {
            TreeNode successorParent = node, successor = node.right;
            while (successor.left != null) {
                successorParent = successor;
                successor = successor.left;
            }
            node.val = successor.val;
            if (successorParent == node) successorParent.right = successor.right;
            else successorParent.left = successor.right;
            return guard.left;
        }
        TreeNode child = node.left != null ? node.left : node.right;
        if (onLeft) parent.left = child;
        else parent.right = child;
        return guard.left;
    }
}
