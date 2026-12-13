import java.util.*;

class Solution {
    public boolean isBalanced(TreeNode root) {
        // check the condition at every node on its own, measuring both heights from scratch each time
        boolean ok = true;
        ArrayDeque<TreeNode> queue = new ArrayDeque<>();
        if (root != null) queue.add(root);
        while (!queue.isEmpty()) {
            TreeNode node = queue.poll();
            if (Math.abs(height(node.left) - height(node.right)) > 1) ok = false;
            if (node.left != null) queue.add(node.left);
            if (node.right != null) queue.add(node.right);
        }
        return ok;
    }

    private int height(TreeNode node) {
        return node == null ? 0 : 1 + Math.max(height(node.left), height(node.right));
    }
}
