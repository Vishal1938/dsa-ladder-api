import java.util.*;

class Solution {
    public boolean hasPathSum(TreeNode root, int target) {
        List<Long> leafSums = new ArrayList<>();             // work out every root-to-leaf total, then look
        gather(root, 0, leafSums);
        return leafSums.contains((long) target);
    }

    private void gather(TreeNode node, long sum, List<Long> leafSums) {
        if (node == null) return;
        sum += node.val;
        if (node.left == null && node.right == null) {
            leafSums.add(sum);
            return;
        }
        gather(node.left, sum, leafSums);
        gather(node.right, sum, leafSums);
    }
}
