import java.util.*;

class Solution {
    public List<Integer> distanceK(TreeNode root, int target, int k) {
        Map<TreeNode, TreeNode> parent = new HashMap<>();
        TreeNode from = null;
        ArrayDeque<TreeNode> queue = new ArrayDeque<>();
        queue.add(root);
        while (!queue.isEmpty()) {                           // one walk gives the parent links and the target
            TreeNode node = queue.poll();
            if (node.val == target) from = node;
            if (node.left != null) {
                parent.put(node.left, node);
                queue.add(node.left);
            }
            if (node.right != null) {
                parent.put(node.right, node);
                queue.add(node.right);
            }
        }
        List<Integer> out = new ArrayList<>();
        Set<TreeNode> seen = new HashSet<>();
        queue.clear();
        queue.add(from);
        seen.add(from);
        for (int step = 0; !queue.isEmpty(); step++) {
            for (int waiting = queue.size(); waiting > 0; waiting--) {
                TreeNode node = queue.poll();
                if (step == k) {
                    out.add(node.val);
                    continue;
                }
                for (TreeNode next : new TreeNode[]{node.left, node.right, parent.get(node)})
                    if (next != null && seen.add(next)) queue.add(next);
            }
            if (step == k) break;
        }
        Collections.sort(out);
        return out;
    }
}
