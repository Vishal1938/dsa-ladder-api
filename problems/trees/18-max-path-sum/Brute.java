import java.util.*;

class Solution {
    public long maxPathSum(TreeNode root) {
        Map<TreeNode, Long> down = new HashMap<>();          // best downward total from each node, children first
        down.put(null, 0L);
        List<TreeNode> order = deepestFirst(root);
        for (TreeNode node : order)
            down.put(node, node.val + Math.max(0, Math.max(down.get(node.left), down.get(node.right))));
        long best = Long.MIN_VALUE;
        for (TreeNode node : order)
            best = Math.max(best, node.val + Math.max(0, down.get(node.left)) + Math.max(0, down.get(node.right)));
        return best;
    }

    /** Every node with all of its descendants before it, using an explicit stack. */
    private List<TreeNode> deepestFirst(TreeNode root) {
        List<TreeNode> out = new ArrayList<>();
        ArrayDeque<TreeNode> stack = new ArrayDeque<>();
        if (root != null) stack.push(root);
        while (!stack.isEmpty()) {
            TreeNode node = stack.pop();
            out.add(node);
            if (node.left != null) stack.push(node.left);
            if (node.right != null) stack.push(node.right);
        }
        Collections.reverse(out);                    // a reversed preorder has every child before its parent
        return out;
    }
}
