import java.util.*;

class Solution {
    public TreeNode delete(TreeNode root, int key) {
        if (root == null) return null;
        if (key < root.val) {
            root.left = delete(root.left, key);
        } else if (key > root.val) {
            root.right = delete(root.right, key);
        } else if (root.left == null) {
            return root.right;                               // no left child: the right one takes its place
        } else if (root.right == null) {
            return root.left;
        } else {
            TreeNode successor = root.right;                 // smallest value on the right
            while (successor.left != null) successor = successor.left;
            root.val = successor.val;
            root.right = delete(root.right, successor.val);
        }
        return root;
    }
}
