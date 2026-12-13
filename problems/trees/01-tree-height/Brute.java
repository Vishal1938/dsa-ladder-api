import java.util.*;

class Solution {
    public int maxDepth(TreeNode root) {
        int layers = 0;                              // count the levels with a queue instead of recursing
        ArrayDeque<TreeNode> queue = new ArrayDeque<>();
        if (root != null) queue.add(root);
        while (!queue.isEmpty()) {
            layers++;
            for (int waiting = queue.size(); waiting > 0; waiting--) {
                TreeNode node = queue.poll();
                if (node.left != null) queue.add(node.left);
                if (node.right != null) queue.add(node.right);
            }
        }
        return layers;
    }
}
