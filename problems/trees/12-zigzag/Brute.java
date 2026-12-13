import java.util.*;

class Solution {
    public List<List<Integer>> zigzag(TreeNode root) {
        List<List<Integer>> out = levels(root);
        for (int i = 1; i < out.size(); i += 2) Collections.reverse(out.get(i));
        return out;
    }

    /** The values of each level, left to right, collected depth first instead of with a queue. */
    private List<List<Integer>> levels(TreeNode root) {
        List<List<Integer>> out = new ArrayList<>();
        collect(root, 0, out);
        return out;
    }

    private void collect(TreeNode node, int depth, List<List<Integer>> out) {
        if (node == null) return;
        if (depth == out.size()) out.add(new ArrayList<>());
        out.get(depth).add(node.val);
        collect(node.left, depth + 1, out);          // the whole left subtree lands before the right one starts
        collect(node.right, depth + 1, out);
    }
}
