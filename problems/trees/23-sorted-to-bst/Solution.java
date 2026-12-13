import java.util.*;

class Solution {
    public TreeNode sortedToBST(int[] sorted) {
        return build(sorted, 0, sorted.length - 1);
    }

    /** The tree for sorted[lo..hi], rooted at the left of the two middles. */
    private TreeNode build(int[] sorted, int lo, int hi) {
        if (lo > hi) return null;
        int mid = (lo + hi) / 2;
        TreeNode node = new TreeNode(sorted[mid]);
        node.left = build(sorted, lo, mid - 1);
        node.right = build(sorted, mid + 1, hi);
        return node;
    }
}
