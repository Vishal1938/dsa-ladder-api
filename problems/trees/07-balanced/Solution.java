import java.util.*;

class Solution {
    public boolean isBalanced(TreeNode root) {
        return heightOrBroken(root) >= 0;
    }

    /** The height of this subtree, or -1 as soon as anything inside it is out of balance. */
    private int heightOrBroken(TreeNode node) {
        if (node == null) return 0;
        int left = heightOrBroken(node.left);
        if (left < 0) return -1;
        int right = heightOrBroken(node.right);
        if (right < 0) return -1;
        if (Math.abs(left - right) > 1) return -1;
        return 1 + Math.max(left, right);
    }
}
