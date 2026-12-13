import java.util.*;

class Solution {
    private int cursor;

    public TreeNode buildPreIn(int[] preorder, int[] inorder) {
        cursor = 0;
        return build(preorder, inorder, 0, inorder.length - 1);
    }

    private TreeNode build(int[] preorder, int[] inorder, int lo, int hi) {
        if (lo > hi) return null;
        int value = preorder[cursor++];
        int at = lo;
        while (inorder[at] != value) at++;                   // hunt for the root by hand, every single time
        TreeNode node = new TreeNode(value);
        node.left = build(preorder, inorder, lo, at - 1);
        node.right = build(preorder, inorder, at + 1, hi);
        return node;
    }
}
