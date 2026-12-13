import java.util.*;

class Solution {
    private int cursor;

    public TreeNode buildPreIn(int[] preorder, int[] inorder) {
        Map<Integer, Integer> where = new HashMap<>();       // value -> its place in the inorder walk
        for (int i = 0; i < inorder.length; i++) where.put(inorder[i], i);
        cursor = 0;
        return build(preorder, where, 0, inorder.length - 1);
    }

    /** The subtree whose inorder walk is the stretch lo..hi; preorder is consumed left to right. */
    private TreeNode build(int[] preorder, Map<Integer, Integer> where, int lo, int hi) {
        if (lo > hi) return null;
        int value = preorder[cursor++];
        TreeNode node = new TreeNode(value);
        int at = where.get(value);
        node.left = build(preorder, where, lo, at - 1);
        node.right = build(preorder, where, at + 1, hi);
        return node;
    }
}
