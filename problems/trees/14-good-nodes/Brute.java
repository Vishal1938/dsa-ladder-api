import java.util.*;

class Solution {
    public int goodNodes(TreeNode root) {
        // the same idea driven by an explicit stack of (node, best so far) instead of by recursion
        int good = 0;
        ArrayDeque<Object[]> stack = new ArrayDeque<>();
        if (root != null) stack.push(new Object[]{root, (long) root.val});
        while (!stack.isEmpty()) {
            Object[] top = stack.pop();
            TreeNode node = (TreeNode) top[0];
            long best = (Long) top[1];
            if (node.val >= best) good++;
            long now = Math.max(best, node.val);
            if (node.left != null) stack.push(new Object[]{node.left, now});
            if (node.right != null) stack.push(new Object[]{node.right, now});
        }
        return good;
    }
}
