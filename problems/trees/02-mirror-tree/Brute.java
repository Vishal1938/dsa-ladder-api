import java.util.*;

class Solution {
    public TreeNode invert(TreeNode root) {
        ArrayDeque<TreeNode> queue = new ArrayDeque<>();     // the same swap, driven by a queue
        if (root != null) queue.add(root);
        while (!queue.isEmpty()) {
            TreeNode node = queue.poll();
            TreeNode swap = node.left;
            node.left = node.right;
            node.right = swap;
            if (node.left != null) queue.add(node.left);
            if (node.right != null) queue.add(node.right);
        }
        return root;
    }
}
