import java.util.*;

class Solution {
    public int lca(TreeNode root, int p, int q) {
        // walk up from each of them instead: the first node of q's line that p's line also has is the answer
        Map<TreeNode, TreeNode> parent = parents(root);
        TreeNode pNode = null, qNode = null;
        for (TreeNode node : allNodes(root)) {
            if (node.val == p) pNode = node;
            if (node.val == q) qNode = node;
        }
        Set<TreeNode> pLine = new HashSet<>();
        for (TreeNode at = pNode; at != null; at = parent.get(at)) pLine.add(at);
        for (TreeNode at = qNode; at != null; at = parent.get(at)) if (pLine.contains(at)) return at.val;
        return root.val;
    }

    /** Each node's parent, from one walk over the tree. */
    private Map<TreeNode, TreeNode> parents(TreeNode root) {
        Map<TreeNode, TreeNode> parent = new HashMap<>();
        for (TreeNode node : allNodes(root)) {
            if (node.left != null) parent.put(node.left, node);
            if (node.right != null) parent.put(node.right, node);
        }
        return parent;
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
