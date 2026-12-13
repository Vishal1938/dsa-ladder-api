import java.util.*;

class Solution {
    public boolean sameTree(TreeNode a, TreeNode b) {
        ArrayDeque<TreeNode[]> pairs = new ArrayDeque<>();    // walk both trees with one queue of pairs
        pairs.add(new TreeNode[]{a, b});
        while (!pairs.isEmpty()) {
            TreeNode[] pair = pairs.poll();
            TreeNode x = pair[0], y = pair[1];
            if (x == null || y == null) {
                if (x != y) return false;
                continue;
            }
            if (x.val != y.val) return false;
            pairs.add(new TreeNode[]{x.left, y.left});
            pairs.add(new TreeNode[]{x.right, y.right});
        }
        return true;
    }
}
