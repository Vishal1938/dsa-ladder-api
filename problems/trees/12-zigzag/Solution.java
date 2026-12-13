import java.util.*;

class Solution {
    public List<List<Integer>> zigzag(TreeNode root) {
        List<List<Integer>> out = new ArrayList<>();
        ArrayDeque<TreeNode> queue = new ArrayDeque<>();
        if (root != null) queue.add(root);
        while (!queue.isEmpty()) {
            int waiting = queue.size();
            List<Integer> level = new ArrayList<>(waiting);
            while (waiting-- > 0) {
                TreeNode node = queue.poll();
                level.add(node.val);
                if (node.left != null) queue.add(node.left);
                if (node.right != null) queue.add(node.right);
            }
            if (out.size() % 2 == 1) Collections.reverse(level);     // every second level is drawn backwards
            out.add(level);
        }
        return out;
    }
}
