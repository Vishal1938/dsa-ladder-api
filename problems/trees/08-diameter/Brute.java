import java.util.*;

class Solution {
    public int diameter(TreeNode root) {
        Map<TreeNode, Integer> height = new HashMap<>();     // every height worked out once, children first
        height.put(null, 0);
        List<TreeNode> order = deepestFirst(root);
        for (TreeNode node : order) height.put(node, 1 + Math.max(height.get(node.left), height.get(node.right)));
        int best = 0;
        for (TreeNode node : order) best = Math.max(best, height.get(node.left) + height.get(node.right));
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
