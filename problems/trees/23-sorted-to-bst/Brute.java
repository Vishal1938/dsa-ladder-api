import java.util.*;

class Solution {
    public TreeNode sortedToBST(int[] sorted) {
        // the same split, driven by a stack of stretches still to be built
        if (sorted.length == 0) return null;
        TreeNode root = new TreeNode(sorted[(sorted.length - 1) / 2]);
        ArrayDeque<Object[]> todo = new ArrayDeque<>();      // {node, lo, hi} with the node's value already set
        todo.push(new Object[]{root, 0, sorted.length - 1});
        while (!todo.isEmpty()) {
            Object[] job = todo.pop();
            TreeNode node = (TreeNode) job[0];
            int lo = (Integer) job[1], hi = (Integer) job[2], mid = (lo + hi) / 2;
            if (lo <= mid - 1) {
                node.left = new TreeNode(sorted[(lo + mid - 1) / 2]);
                todo.push(new Object[]{node.left, lo, mid - 1});
            }
            if (mid + 1 <= hi) {
                node.right = new TreeNode(sorted[(mid + 1 + hi) / 2]);
                todo.push(new Object[]{node.right, mid + 1, hi});
            }
        }
        return root;
    }
}
