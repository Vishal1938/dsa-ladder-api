import java.util.*;

class Solution {
    public int infectionTime(TreeNode root, int start) {
        Map<TreeNode, TreeNode> parent = new HashMap<>();
        TreeNode from = null;
        ArrayDeque<TreeNode> queue = new ArrayDeque<>();
        queue.add(root);
        while (!queue.isEmpty()) {
            TreeNode node = queue.poll();
            if (node.val == start) from = node;
            if (node.left != null) {
                parent.put(node.left, node);
                queue.add(node.left);
            }
            if (node.right != null) {
                parent.put(node.right, node);
                queue.add(node.right);
            }
        }
        Set<TreeNode> seen = new HashSet<>();
        queue.clear();
        queue.add(from);
        seen.add(from);
        int minutes = -1;
        while (!queue.isEmpty()) {                           // one round of the queue is one minute
            minutes++;
            for (int waiting = queue.size(); waiting > 0; waiting--) {
                TreeNode node = queue.poll();
                for (TreeNode next : new TreeNode[]{node.left, node.right, parent.get(node)})
                    if (next != null && seen.add(next)) queue.add(next);
            }
        }
        return minutes;
    }
}
