import java.util.*;

class Solution {
    public List<Integer> distanceK(TreeNode root, int target, int k) {
        Map<TreeNode, TreeNode> parent = parents(root);
        TreeNode from = null;
        for (TreeNode node : allNodes(root)) if (node.val == target) from = node;
        Map<TreeNode, Integer> away = new HashMap<>();
        away.put(from, 0);
        ArrayDeque<TreeNode> queue = new ArrayDeque<>();
        queue.add(from);
        while (!queue.isEmpty()) {
            TreeNode node = queue.poll();
            for (TreeNode next : new TreeNode[]{node.left, node.right, parent.get(node)}) {
                if (next == null || away.containsKey(next)) continue;
                away.put(next, away.get(node) + 1);
                queue.add(next);
            }
        }
        List<Integer> out = new ArrayList<>();
        for (Map.Entry<TreeNode, Integer> e : away.entrySet()) if (e.getValue() == k) out.add(e.getKey().val);
        Collections.sort(out);
        return out;
    }

    /** Each node's parent, searched for from the root once per node: fine on paper, quadratic on a long chain. */
    private Map<TreeNode, TreeNode> parents(TreeNode root) {
        Map<TreeNode, TreeNode> parent = new HashMap<>();
        for (TreeNode node : allNodes(root)) parent.put(node, findParent(root, node));
        return parent;
    }

    private TreeNode findParent(TreeNode root, TreeNode child) {
        for (TreeNode node : allNodes(root)) if (node.left == child || node.right == child) return node;
        return null;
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
