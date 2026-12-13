import java.util.*;

class Solution {
    public long maxWidth(TreeNode root) {
        // keep each level as the full run of positions between its end nodes, gaps included, and measure that
        List<TreeNode> level = new ArrayList<>();
        if (root != null) level.add(root);
        long best = 0;
        while (!level.isEmpty()) {
            best = Math.max(best, level.size());
            List<TreeNode> next = new ArrayList<>(2 * level.size());
            for (TreeNode node : level) {
                next.add(node == null ? null : node.left);
                next.add(node == null ? null : node.right);
            }
            int from = 0, to = next.size();
            while (from < to && next.get(from) == null) from++;
            while (to > from && next.get(to - 1) == null) to--;
            level = new ArrayList<>(next.subList(from, to));
        }
        return best;
    }
}
