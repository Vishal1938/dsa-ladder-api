import java.util.*;

class Solution {
    public long countPathSums(TreeNode root, long target) {
        long total = 0;
        for (TreeNode start : allNodes(root)) total += downwards(start, 0, target);   // try every start node
        return total;
    }

    private long downwards(TreeNode node, long sum, long target) {
        if (node == null) return 0;
        sum += node.val;
        return (sum == target ? 1 : 0) + downwards(node.left, sum, target) + downwards(node.right, sum, target);
    }

    /** Every node of the tree, in breadth-first order. */
    private List<TreeNode> allNodes(TreeNode root) {
        List<TreeNode> out = new ArrayList<>();
        ArrayDeque<TreeNode> queue = new ArrayDeque<>();
        if (root != null) queue.add(root);
        while (!queue.isEmpty()) {
            TreeNode node = queue.poll();
            out.add(node);
            if (node.left != null) queue.add(node.left);
            if (node.right != null) queue.add(node.right);
        }
        return out;
    }
}
