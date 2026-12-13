import java.util.*;

class Solution {
    public long sumNumbers(TreeNode root) {
        return total(root, 0);
    }

    /** The total of every number spelled out from here down, given the digits already read. */
    private long total(TreeNode node, long sofar) {
        if (node == null) return 0;
        long here = sofar * 10 + node.val;
        if (node.left == null && node.right == null) return here;
        return total(node.left, here) + total(node.right, here);
    }
}
