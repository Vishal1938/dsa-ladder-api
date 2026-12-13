import java.util.*;

class Solution {
    private int seen;
    private int answer;

    public int kthSmallest(TreeNode root, int k) {
        seen = 0;
        answer = 0;
        walk(root, k);
        return answer;
    }

    private void walk(TreeNode node, int k) {
        if (node == null || seen >= k) return;
        walk(node.left, k);                                  // everything smaller comes first
        if (++seen == k) answer = node.val;
        walk(node.right, k);
    }
}
