import java.util.*;

class Solution {
    public boolean isValidBST(TreeNode root) {
        List<Integer> seen = new ArrayList<>();               // in a search tree, an inorder walk comes out sorted
        inorder(root, seen);
        for (int i = 1; i < seen.size(); i++) if (seen.get(i - 1) >= seen.get(i)) return false;
        return true;
    }

    private void inorder(TreeNode node, List<Integer> seen) {
        if (node == null) return;
        inorder(node.left, seen);
        seen.add(node.val);
        inorder(node.right, seen);
    }
}
