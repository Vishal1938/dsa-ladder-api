import java.util.*;

class Solution {
    public List<Integer> rightView(TreeNode root) {
        List<Integer> out = new ArrayList<>();
        ArrayDeque<TreeNode> queue = new ArrayDeque<>();
        if (root != null) queue.add(root);
        while (!queue.isEmpty()) {
            int waiting = queue.size();
            for (int left = waiting; left > 0; left--) {
                TreeNode node = queue.poll();
                if (left == 1) out.add(node.val);            // the last one taken off this level
                if (node.left != null) queue.add(node.left);
                if (node.right != null) queue.add(node.right);
            }
        }
        return out;
    }
}
