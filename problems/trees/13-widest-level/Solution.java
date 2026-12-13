import java.util.*;

class Solution {
    public long maxWidth(TreeNode root) {
        if (root == null) return 0;
        List<TreeNode> level = new ArrayList<>();
        List<Long> at = new ArrayList<>();
        level.add(root);
        at.add(0L);
        long best = 0;
        while (!level.isEmpty()) {
            long first = at.get(0);
            best = Math.max(best, at.get(at.size() - 1) - first + 1);
            List<TreeNode> nextLevel = new ArrayList<>();
            List<Long> nextAt = new ArrayList<>();
            for (int i = 0; i < level.size(); i++) {
                TreeNode node = level.get(i);
                long p = at.get(i) - first;                  // re-based, so the numbers cannot run away
                if (node.left != null) {
                    nextLevel.add(node.left);
                    nextAt.add(2 * p);
                }
                if (node.right != null) {
                    nextLevel.add(node.right);
                    nextAt.add(2 * p + 1);
                }
            }
            level = nextLevel;
            at = nextAt;
        }
        return best;
    }
}
